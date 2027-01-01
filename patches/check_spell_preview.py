"""Read-only source and data checks. Does not execute the C++ renderer."""
from copy import deepcopy
from pathlib import Path
import re

from check_aegrenal_water_magic import ROOT, load_context, legacy_spells, merge


def main():
    engine = ROOT / "temp/vcmi-source-1.7.4"
    client = engine / "client"
    source = (client / "windows/SpellPreview.cpp").read_text(encoding="utf8")
    assert '#include "../../lib/Point.h"' in source
    window = (client / "windows/CSpellWindow.cpp").read_text(encoding="utf8")
    assert window.count("spellBookDescription(*mySpell, owner->myHero, schoolLevel)") == 2
    assert " + dmgInfo" in window and "estimateSpellDamage(" in window
    assert "windows/SpellPreview.cpp" in (client / "CMakeLists.txt").read_text(encoding="utf8")
    enums = (engine / "lib/bonuses/BonusEnum.h").read_text(encoding="utf8")
    for bonus in re.findall(r"BonusType::(\w+)", source):
        assert f"BONUS_NAME({bonus})" in enums, bonus
    for token in ("getDescriptionTranslated", "getEnchantPower", "getSpecificSpellBonus",
                  "getSpellBonus", "healthValueSpecial", "killByPercentage", "killByCount",
                  "summonByHealth", "100 - value", "SpellID::SHIELD", "SpellID::AIR_SHIELD",
                  "BonusType::MORALE", "BonusType::STACKS_SPEED", "return original;"):
        assert token in source, token
    log = Path.home() / "Documents/My Games/vcmi/logs/VCMI_Client_log.txt"
    order, _, spells, _ = load_context(log)
    legacy = legacy_spells()
    # Snapshot expectations for a power-20 hero, before specialty and target modifiers.
    examples = {
        "fireball": ("core:damage", [315, 315, 330, 360]),
        "inferno": ("core:damage", [420, 420, 440, 480]),
        "cure": ("core:heal", [110, 110, 120, 130]),
        "resurrection": ("core:heal", [1040, 1040, 1080, 1160]),
        "fireElemental": ("core:summon", [40, 40, 60, 80]),
        "hypnotize": ("HYPNOTIZED", [1010, 1050, 1100, 1200]),
        "mirth": ("MORALE", [2, 2, 4, 8]),
        "slow": ("STACKS_SPEED", [-25, -25, -50, -50]),
        "shield": ("GENERAL_DAMAGE_REDUCTION", [15, 15, 30, 30]),
        "airShield": ("GENERAL_DAMAGE_REDUCTION", [25, 25, 50, 50]),
    }
    for name, (kind, expected) in examples.items():
        spell = spells["core:" + name]
        row = legacy[spell["index"]]
        levels = spell["levels"]
        for n, key in enumerate(("none", "basic", "advanced", "expert")):
            level = merge(deepcopy(levels["base"]), levels.get(key, {}))
            fixed = level.get("power", int(row[12 + n]))
            entries = level.get("battleEffects", level.get("effects", {}))
            effect = next(e for e in entries.values() if e["type"] == kind)
            if kind == "core:summon":
                value = 20 * fixed
            elif kind in ("MORALE", "STACKS_SPEED"):
                value = effect["val"]
            elif kind == "GENERAL_DAMAGE_REDUCTION":
                value = 100 - effect.get("val", fixed)
            else:
                value = 20 * spell.get("power", int(row[11])) + fixed
            assert value == expected[n], (name, key, value, expected[n])
    print(f"Static checks passed: {len(order)} mods, {len(examples)*4} reference values")


if __name__ == "__main__":
    main()
