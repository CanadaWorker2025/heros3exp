"""Read-only Gabriel Earth magic audit using the shared registered-content loader."""
import argparse
import copy
import json
from pathlib import Path

from check_aegrenal_water_magic import ROOT, canonical, direct_dependencies, load_context, registry


HERO = "cathedral:sveneld"


def check(hero, candidates, manifests):
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    learned_list = [canonical(s, "core" if s == "slow" else "cathedral") for s in hero["spellbook"]]
    learned = set(learned_list)
    bonuses = hero["specialty"]["bonuses"]
    grants = {canonical(b["subtype"], "cathedral") for b in bonuses.values() if b["type"] == "SPELL"}
    special = {k for k, v in candidates.items() if v.get("flags", {}).get("special")}
    require(learned == (set(candidates) - special) | {"core:slow"}, "Learned spell set mismatch")
    require(len(learned_list) == len(learned), "Duplicate learned spells")
    require(grants == special, "Special spell authorization mismatch")
    require(bonuses.get("earthMagicExpert") == {
        "type": "MAGIC_SCHOOL_SKILL", "subtype": "spellSchool.earth", "val": 3, "valueType": "BASE_NUMBER"
    }, "Missing unconditional expert Earth mastery")
    for bonus in bonuses.values():
        if bonus["type"] == "SPELL":
            require(bonus["val"] == 3 and bonus["valueType"] == "BASE_NUMBER", "Non-expert special grant")
    accessible = direct_dependencies("cathedral", manifests) | {"cathedral"}
    missing = sorted(({k.split(":", 1)[0] for k in candidates} | {"hota.bulwark"}) - accessible)
    require(not missing, "Missing direct dependencies: " + str(missing))
    require(hero["skills"] == [{"level": "basic", "skill": "wisdom"},
                               {"level": "basic", "skill": "hota.bulwark:runes"}], "Initial Wisdom/Runes mismatch")
    require(bonuses["luckReduce"]["val"] == -2, "Original luck reduction changed")
    require(bonuses["bless"]["val"] == 10 and
            bonuses["bless"]["updater"] == "TIMES_HERO_LEVEL_DIVIDE_STACK_LEVEL", "Bless growth changed")
    for name, spell in [("openingBless", "spell.bless"), ("openingVampirism", "spell.vampirism")]:
        require(bonuses[name] == {"type": "OPENING_BATTLE_SPELL", "subtype": spell,
                                  "val": 50, "valueType": "BASE_NUMBER"}, "Opening spell changed: " + name)
    require(bonuses["vampirismMass"] == {"type": "SPECIAL_PECULIAR_ENCHANT",
                                         "subtype": "spell.vampirism", "addInfo": 0}, "Mass vampirism changed")
    require(not any(b["type"] in ("SPELLS_OF_SCHOOL", "SPELLS_OF_LEVEL") for b in bonuses.values()),
            "Unrequested low-level spell access")
    require("无需学习土系魔法" in hero["texts"]["specialty"]["description"], "Description not updated")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", type=Path, default=Path.home() / "Documents/My Games/vcmi/logs/VCMI_Client_log.txt")
    args = parser.parse_args()
    order, manifests, spells, heroes = load_context(args.log)
    skills = registry(order, manifests, "skills", [])
    if "hota.bulwark:runes" not in skills:
        raise ValueError("Runes skill is not registered in the loaded mod set")
    earth = {k: v for k, v in spells.items() if v.get("school", {}).get("earth") and v.get("level") in (4, 5)}
    candidates = {k: v for k, v in earth.items() if v.get("type") in ("combat", "adventure")}
    hero = heroes[HERO]
    errors = check(hero, candidates, manifests)
    if errors:
        raise ValueError("\n".join(errors))
    notes = (ROOT / "LSF\u7248\u672c\u6539\u52a8.md").read_text(encoding="utf-8-sig")
    section = notes.split("### \u52a0\u5e03\u91cc\u57c3\u5c14\uff08", 1)[1].split("\n### ", 1)[0]
    snapshot = json.loads(section.split("```json\n", 1)[1].split("\n```", 1)[0])
    if snapshot != hero:
        raise ValueError("Version-notes snapshot mismatch")
    if any("`" + k + "`" not in section for k in candidates):
        raise ValueError("Version-notes spell table is incomplete")
    broken = copy.deepcopy(hero)
    broken["spellbook"].remove("core:resurrection")
    if not check(broken, candidates, manifests):
        raise ValueError("Missing-spell negative control failed")
    broken = copy.deepcopy(hero)
    broken["specialty"]["bonuses"]["earthMagicExpert"]["val"] = 0
    if not check(broken, candidates, manifests):
        raise ValueError("Expert-mastery negative control failed")
    broken = copy.deepcopy(hero)
    del broken["specialty"]["bonuses"]["fear"]
    if not check(broken, candidates, manifests):
        raise ValueError("Special-grant negative control failed")
    broken_manifests = copy.deepcopy(manifests)
    config = broken_manifests["cathedral"][1]
    config["depends"] = [d for d in config["depends"] if d.lower() != "tidesofwar"]
    if not any(e.startswith("Missing direct") for e in check(hero, candidates, broken_manifests)):
        raise ValueError("Direct-dependency negative control failed")
    broken = copy.deepcopy(hero)
    broken["skills"][1]["skill"] = "earthMagic"
    if not check(broken, candidates, manifests):
        raise ValueError("Initial-Runes negative control failed")
    print(json.dumps({"status": "PASS (static configuration audit, not gameplay)",
                      "loadedMods": len(order), "registeredSpells": len(spells),
                      "earthSpellCount": len(candidates), "learnedIncludingOriginalSlow": len(hero["spellbook"]),
                      "specialGrants": sum(bool(v.get("flags", {}).get("special")) for v in candidates.values()),
                      "negativeControls": 5,
                      "included": {k: {"name": v.get("name"), "level": v["level"]}
                                   for k, v in sorted(candidates.items())},
                      "excludedAbilities": sorted(set(earth) - set(candidates))}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
