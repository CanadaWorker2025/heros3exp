# Engine patches

`spell-preview.patch` adds a Chinese, client-only spellbook preview to engine
revision `e37728e16`. From a clean matching engine checkout, run
`git apply --check <path-to-patch>` before applying and rebuilding the client.
The working engine tree here already contains these changes. Do not apply twice.
Run `python -B patches/check_spell_preview.py` from the main repository for
source and local configuration checks, not as a substitute for running the game.

`save-name-utf8.patch` fixes the save dialog filename field on Windows and adds
UTF-8/native-path regression tests. Paths are relative to the engine repository.

Apply to a matching VCMI source checkout with `git apply save-name-utf8.patch`,
then rebuild the client. The tests require a build with the unit test target
enabled. This patch does not modify the save format or existing save files.

The source fix has passed static checks only. No compiled client is included.

## Aegrenal Water magic audit

Run `python patches/check_aegrenal_water_magic.py` from the main repository.
Use `--log PATH` to select a client log with a complete mod initialization.
The audit reads registered spell files in the observed mod order and the local
`Hero3Expasion1.83/Data/H3bitmap.lod` legacy spell table. It checks Aegrenal's
learned spells, special spell grants, expert Water mastery, original bonuses,
dependency cycles, direct provider visibility, and the version-notes snapshot.
Fangarm summoning variants are explicitly excluded at the user's request.
Five in-memory negative controls test missing spells, mastery, special grants,
missing direct dependencies and initial Scholar (replacing Leadership).
Transitive dependencies do not grant identifier
access in the current engine.
This is a read-only configuration audit, not gameplay verification. It does not
write user settings or saves, launch the game, or compile anything. New spells
added to the loaded mod set require updating the hero's static spell list.

## Gabriel Earth magic audit

Run `python -B patches/check_gabriel_earth_magic.py`, optionally with `--log PATH`.
It reuses the read-only registered-content loader above, checks all loaded level
4/5 Earth hero spells, special grants, unconditional expert Earth mastery, direct
dependencies, existing opening spells and bonuses, and the version-notes snapshot.
The original Slow spell and basic Wisdom are retained; basic Earth is replaced
with basic Runes (`hota.bulwark:runes`) while expert Earth remains an independent
bonus. Five in-memory negative controls cover missing spells, mastery, special
grants, direct dependencies and initial Runes. Creature abilities are excluded.
This does not verify gameplay.

## Ekaterina Air magic audit

Run `python -B patches/check_ekaterina_air_magic.py`, optionally with `--log PATH`.
It checks all loaded level 4/5 Air hero spells, independent expert Air mastery,
direct provider dependencies, the five original bonuses and starting skills,
matching source/final descriptions, and the version-notes snapshot. Titan's
Lightning Bolt is included by explicit user approval, with a permanent SPELL
grant instead of requiring the artifact. Four in-memory negative controls cover
missing spells, mastery, Titan authorization and direct dependencies. This is
a static audit, not gameplay verification; it does not write user data.
