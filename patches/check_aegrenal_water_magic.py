"""Read-only audit of Aegrenal against registered spells in the last client load."""
import argparse
import copy
import csv
import io
import json
import re
import struct
import zlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "Hero3Expasion1.83"
HERO = "preserve:s_Agrenal"
EXCLUDED_SPELLS = {"asylum:hornSpell", "hota.artifacts:fakeHornSpell", "hota.neutralcreatures:hornSpell"}
TOKENS = re.compile(r'"(?:\\.|[^"\\])*"|//[^\r\n]*|/\*[\s\S]*?\*/')


def read(path):
    text = path.read_text(encoding="utf-8-sig")
    text = TOKENS.sub(lambda m: "" if m[0].startswith("/") else m[0], text)
    text = re.sub(r'"(?:\\.|[^"\\])*"|,(?=\s*[}\]])',
                  lambda m: "" if m[0] == "," else m[0], text)
    return json.loads(text)


def merge(base, patch):
    if not isinstance(base, dict) or not isinstance(patch, dict):
        return copy.deepcopy(patch)
    for key, value in patch.items():
        target, _, flag = key.partition("#")
        base[target] = copy.deepcopy(value) if flag == "override" else merge(base.get(target), value)
    return base


def canonical(identifier, scope):
    owner, name = identifier.split(":", 1) if ":" in identifier else (scope, identifier)
    return owner.lower() + ":" + name.removeprefix("spell.")


def legacy_spells():
    with (GAME / "Data/H3bitmap.lod").open("rb") as stream:
        count = struct.unpack_from("<I", stream.read(92), 8)[0]
        for _ in range(count):
            entry = stream.read(32)
            if entry[:16].split(b"\0")[0].lower() == b"sptraits.txt":
                offset, size, _, compressed = struct.unpack_from("<IIII", entry, 16)
                stream.seek(offset)
                data = stream.read(compressed or size)
                if compressed:
                    data = zlib.decompress(data)
                rows = csv.reader(io.StringIO(data.decode("gb18030")), delimiter="\t")
                return [r for r in rows if len(r) > 7 and r[2].strip().isdigit()]
    raise ValueError("SPTRAITS.TXT not found")


def registry(order, manifests, section, legacy):
    definitions, patches = {}, []
    for scope in order:
        manifest, config = manifests[scope]
        if not config.get(section):
            continue
        content = GAME if scope == "core" else next(
            p for p in manifest.parent.iterdir() if p.is_dir() and p.name.lower() == "content")
        for name in config.get(section, []):
            path = content / name
            if path.suffix.lower() != ".json":
                path = Path(str(path) + ".json")
            for key, value in read(path).items():
                identifier = canonical(key, scope)
                if ":" in key and identifier.split(":", 1)[0] != scope:
                    patches.append((identifier, value))
                    continue
                base = {}
                index = value.get("index")
                if section == "spells" and scope == "core" and isinstance(index, int) and index < len(legacy):
                    row = legacy[index]
                    base = {"name": row[0], "level": int(row[2]),
                            "type": "adventure" if index < 10 else "combat" if index < 70 else "ability",
                            "school": {s: row[c].strip() == "x" for s, c in
                                       [("earth", 3), ("water", 4), ("fire", 5), ("air", 6)]}}
                definitions[identifier] = merge(merge(base, definitions.get(identifier, {})), value)
    for identifier, patch in patches:
        if identifier not in definitions:
            raise ValueError("Patch without definition: " + identifier)
        definitions[identifier] = merge(definitions[identifier], patch)
    return definitions


def direct_dependencies(scope, manifests):
    result = {d.lower() for d in manifests[scope][1].get("depends", [])}
    if scope != "core":
        result.add("core")
    if "." in scope:
        result.update((scope.rsplit(".", 1)[0], scope.split(".", 1)[0]))
    return result


def closure(scope, manifests, chain=()):
    if scope in chain:
        raise ValueError("Dependency cycle: " + " -> ".join(chain + (scope,)))
    result = {scope, "core"}
    if scope != "core":
        for dependency in direct_dependencies(scope, manifests):
            result |= closure(dependency, manifests, chain + (scope,))
    return result


def check(hero, candidates, manifests):
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    learned_list = [canonical(s, "preserve") for s in hero["spellbook"]]
    learned = set(learned_list)
    bonuses = hero["specialty"]["bonuses"]
    grants = {canonical(b["subtype"], "preserve") for b in bonuses.values() if b["type"] == "SPELL"}
    require(not (learned | grants) & EXCLUDED_SPELLS, "Removed fangarm summoning spell is still granted")
    special = {k for k, v in candidates.items() if v.get("flags", {}).get("special")}
    require(learned == set(candidates) - special,
            "Learned mismatch: missing=" + str(sorted(set(candidates) - special - learned)) +
            " extra=" + str(sorted(learned - (set(candidates) - special))))
    require(grants == special | {"preserve:choir"}, "Special SPELL authorization mismatch")
    require(len(learned) == len(learned_list), "Duplicate learned spells")
    require(bonuses.get("waterMagicExpert") == {
        "type": "MAGIC_SCHOOL_SKILL", "subtype": "spellSchool.water", "val": 3, "valueType": "BASE_NUMBER"
    }, "Missing unconditional expert Water mastery")
    require(hero["skills"] == [{"level": "basic", "skill": "wisdom"},
                               {"level": "basic", "skill": "scholar"}], "Initial Wisdom/Scholar mismatch")
    require(not any(b["type"] in ("SPELLS_OF_SCHOOL", "SPELLS_OF_LEVEL") for b in bonuses.values()),
            "Unrequested school/level-wide spell access")
    expected = {
        "choir": {"type": "OPENING_BATTLE_SPELL", "subtype": "spell.choir", "val": 17, "valueType": "BASE_NUMBER"},
        "bind": {"subtype": "spell.choir", "type": "SPELL", "val": 1, "valueType": "BASE_NUMBER"},
        "extraCast": {"type": "HERO_SPELL_CASTS_PER_COMBAT_TURN", "val": 1,
                      "valueType": "ADDITIVE_VALUE", "stacking": "aegrenalExtraCast"},
        "levelCast": {"type": "HERO_SPELL_CASTS_PER_COMBAT_TURN", "val": 1,
                      "valueType": "ADDITIVE_VALUE", "stacking": "aegrenalLevelCast",
                      "updater": {"type": "TIMES_HERO_LEVEL", "stepSize": 15}},
    }
    for key, value in expected.items():
        require(bonuses.get(key) == value, "Existing bonus changed: " + key)
    for bonus in bonuses.values():
        if bonus["type"] == "SPELL" and canonical(bonus["subtype"], "preserve") in special:
            require(bonus["val"] == 3 and bonus["valueType"] == "BASE_NUMBER",
                    "Special spell is not expert: " + bonus["subtype"])
    # IdentifierStorage checks direct dependencies, not their transitive closure.
    accessible = direct_dependencies("preserve", manifests) | {"preserve"}
    missing = sorted({k.split(":", 1)[0] for k in candidates} - accessible)
    require(not missing, "Missing direct spell provider dependencies: " + str(missing))
    require("无需学习水系魔法" in hero["texts"]["specialty"]["description"], "Description not updated")
    return errors


def load_context(log_path):
    observed = re.findall(r"Parsing mod: (?:OK|Issues found!) \(([^)]+)\)",
                          log_path.read_text(encoding="utf-8-sig", errors="replace"))
    if "core" not in observed:
        raise ValueError("No client initialization in log")
    order = list(dict.fromkeys(observed[len(observed) - 1 - observed[::-1].index("core"):]))
    manifests = {"core": (GAME / "config/gameConfig.json", read(GAME / "config/gameConfig.json"))}
    for path in (GAME / "Mods").rglob("mod.json"):
        parts = path.relative_to(GAME / "Mods").parts[:-1]
        scope = ".".join(p.lower() for p in parts if p.lower() != "mods")
        if scope in order:
            manifests[scope] = (path, read(path))
    if set(order) != set(manifests):
        raise ValueError("Loaded mod manifest missing")
    for scope in order:
        closure(scope, manifests)
    spells = registry(order, manifests, "spells", legacy_spells())
    heroes = registry(order, manifests, "heroes", [])
    return order, manifests, spells, heroes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", type=Path, default=Path.home() / "Documents/My Games/vcmi/logs/VCMI_Client_log.txt")
    args = parser.parse_args()
    order, manifests, spells, heroes = load_context(args.log)
    water = {k: v for k, v in spells.items() if v.get("school", {}).get("water") and v.get("level") in (4, 5)}
    candidates = {k: v for k, v in water.items()
                  if v.get("type") in ("combat", "adventure") and k not in EXCLUDED_SPELLS}
    errors = check(heroes[HERO], candidates, manifests)
    if errors:
        raise ValueError("\n".join(errors))
    notes = (ROOT / "LSF\u7248\u672c\u6539\u52a8.md").read_text(encoding="utf-8-sig")
    section = notes.split("### \u827e\u683c\u745e\u5948\u5c14\uff08", 1)[1].split("\n### ", 1)[0]
    snapshot = json.loads(section.split("```json\n", 1)[1].split("\n```", 1)[0])
    if snapshot != heroes[HERO]:
        raise ValueError("Version notes snapshot does not match the merged hero")
    for identifier in candidates:
        if "`" + identifier + "`" not in section:
            raise ValueError("Version notes omit spell: " + identifier)
    # Negative controls ensure missing spells and broken mastery are actually detected.
    broken = copy.deepcopy(heroes[HERO])
    broken["spellbook"].remove("core:clone")
    if not check(broken, candidates, manifests):
        raise ValueError("Missing-spell negative control failed")
    broken = copy.deepcopy(heroes[HERO])
    broken["specialty"]["bonuses"]["waterMagicExpert"]["val"] = 0
    if not check(broken, candidates, manifests):
        raise ValueError("Mastery negative control failed")
    broken = copy.deepcopy(heroes[HERO])
    del broken["specialty"]["bonuses"]["specialClone"]
    if not check(broken, candidates, manifests):
        raise ValueError("Special-authorization negative control failed")
    broken_manifests = copy.deepcopy(manifests)
    config = broken_manifests["preserve"][1]
    config["depends"] = [d for d in config["depends"] if d.lower() not in ("courtyard", "newoldspells+")]
    if not any(e.startswith("Missing direct") for e in check(heroes[HERO], candidates, broken_manifests)):
        raise ValueError("Direct-dependency negative control failed")
    broken = copy.deepcopy(heroes[HERO])
    broken["skills"][1]["skill"] = "leadership"
    if not check(broken, candidates, manifests):
        raise ValueError("Initial-Scholar negative control failed")
    print(json.dumps({"status": "PASS (static configuration audit, not gameplay)",
                      "loadedMods": len(order), "registeredSpells": len(spells),
                      "learned": len(heroes[HERO]["spellbook"]),
                      "specialGrants": sum(bool(v.get("flags", {}).get("special")) for v in candidates.values()),
                      "negativeControls": 5,
                      "included": {k: {"name": v.get("name"), "level": v["level"],
                                       "special": bool(v.get("flags", {}).get("special"))}
                                   for k, v in sorted(candidates.items())},
                      "excludedByRequest": sorted(EXCLUDED_SPELLS),
                      "excludedAbilities": sorted(k for k, v in water.items() if v.get("type") == "ability")},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
