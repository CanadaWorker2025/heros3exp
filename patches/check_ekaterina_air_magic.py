"""Read-only Ekaterina Air magic audit against the last loaded mod set."""
import argparse
import copy
import json
from pathlib import Path

from check_aegrenal_water_magic import ROOT, canonical, direct_dependencies, load_context, read


HERO = "courtyard:14Ekaterina"
ORIGINAL_BONUSES = {
    "diplomaBonus": {"type": "WANDERING_CREATURES_JOIN_BONUS", "val": 4, "valueType": "BASE_NUMBER"},
    "pacifism": {"subtype": "spell.pacifism", "type": "SPELL", "val": 3, "valueType": "INDEPENDENT_MAX"},
    "prayer": {"addInfo": 0, "subtype": "spell.prayer", "type": "SPECIAL_PECULIAR_ENCHANT"},
    "choir": {"type": "OPENING_BATTLE_SPELL", "subtype": "spell.prayer", "val": 50, "valueType": "BASE_NUMBER"},
    "bind": {"subtype": "spell.prayer", "type": "SPELL", "val": 1, "valueType": "BASE_NUMBER"},
}


def check(hero, candidates, manifests):
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    learned_list = [canonical(s, "core" if s == "prayer" else "courtyard") for s in hero["spellbook"]]
    learned = set(learned_list)
    bonuses = hero["specialty"]["bonuses"]
    grants = {canonical(b["subtype"], "core" if b["subtype"] == "spell.prayer" else "courtyard")
              for b in bonuses.values() if b["type"] == "SPELL"}
    special = {k for k, v in candidates.items() if v.get("flags", {}).get("special")}
    require(learned == (set(candidates) - special) | {"core:prayer"}, "Learned spell set mismatch")
    require(len(learned) == len(learned_list), "Duplicate learned spells")
    require(grants == special | {"courtyard:pacifism", "core:prayer"}, "Special spell grant mismatch")
    require(bonuses.get("airMagicExpert") == {"type": "MAGIC_SCHOOL_SKILL", "subtype": "spellSchool.air",
                                             "val": 3, "valueType": "BASE_NUMBER"}, "Expert Air mastery missing")
    for name, value in ORIGINAL_BONUSES.items():
        require(bonuses.get(name) == value, "Original bonus changed: " + name)
    for bonus in bonuses.values():
        if bonus["type"] == "SPELL" and canonical(bonus["subtype"], "courtyard") in special:
            require(bonus["val"] == 3 and bonus["valueType"] == "BASE_NUMBER", "Non-expert special grant")
    require(hero["skills"] == [{"level": "basic", "skill": "wisdom"},
                               {"level": "basic", "skill": "logistics"}], "Initial skills changed")
    accessible = direct_dependencies("courtyard", manifests) | {"courtyard"}
    missing = sorted({k.split(":", 1)[0] for k in candidates} - accessible)
    require(not missing, "Missing direct dependencies: " + str(missing))
    require(not any(b["type"] in ("SPELLS_OF_SCHOOL", "SPELLS_OF_LEVEL") for b in bonuses.values()),
            "Unrequested extra spell access")
    require("无需学习风系魔法" in hero["texts"]["specialty"]["description"], "Description not updated")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", type=Path, default=Path.home() / "Documents/My Games/vcmi/logs/VCMI_Client_log.txt")
    args = parser.parse_args()
    order, manifests, spells, heroes = load_context(args.log)
    air = {k: v for k, v in spells.items() if v.get("school", {}).get("air") and v.get("level") in (4, 5)}
    candidates = {k: v for k, v in air.items() if v.get("type") in ("combat", "adventure")}
    hero = heroes[HERO]
    errors = check(hero, candidates, manifests)
    if errors:
        raise ValueError("\n".join(errors))
    text = read(ROOT / "Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/heroTexts.json")
    if text["14Ekaterina"]["texts"]["specialty"]["description"] != hero["texts"]["specialty"]["description"]:
        raise ValueError("Original and final override descriptions disagree")
    notes = (ROOT / "LSF\u7248\u672c\u6539\u52a8.md").read_text(encoding="utf-8-sig")
    section = notes.split("### \u53f6\u5361\u6377\u7433\u5a1c\uff08", 1)[1].split("\n### ", 1)[0]
    snapshot = json.loads(section.split("```json\n", 1)[1].split("\n```", 1)[0])
    if snapshot != hero or any("`" + k + "`" not in section for k in candidates):
        raise ValueError("Version-notes snapshot or spell list mismatch")
    broken = copy.deepcopy(hero)
    broken["spellbook"].remove("core:fly")
    if not check(broken, candidates, manifests):
        raise ValueError("Missing-spell negative control failed")
    broken = copy.deepcopy(hero)
    broken["specialty"]["bonuses"]["airMagicExpert"]["val"] = 0
    if not check(broken, candidates, manifests):
        raise ValueError("Expert-mastery negative control failed")
    broken = copy.deepcopy(hero)
    del broken["specialty"]["bonuses"]["titanBolt"]
    if not check(broken, candidates, manifests):
        raise ValueError("Titan-grant negative control failed")
    broken_manifests = copy.deepcopy(manifests)
    config = broken_manifests["courtyard"][1]
    config["depends"] = [d for d in config["depends"] if d.lower() != "asylum"]
    if not any(e.startswith("Missing direct") for e in check(hero, candidates, broken_manifests)):
        raise ValueError("Direct-dependency negative control failed")
    print(json.dumps({"status": "PASS (static configuration audit, not gameplay)",
                      "loadedMods": len(order), "registeredSpells": len(spells), "airSpellCount": len(candidates),
                      "learnedIncludingOriginalPrayer": len(hero["spellbook"]), "negativeControls": 4,
                      "specialGrants": sum(bool(v.get("flags", {}).get("special")) for v in candidates.values()),
                      "included": {k: {"name": v.get("name"), "level": v["level"]}
                                   for k, v in sorted(candidates.items())},
                      "excludedAbilities": sorted(set(air) - set(candidates))}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
