# LSF Update Log

## 珍尼：替换大、小头像（2027-01-02）

- 后续按要求调整大头像为脸部特写，保留帽顶并去除肩部。小头像最初采用留边方式，在英雄列表中显得过窄；现改为单独横向裁切脸部、填满48×32区域。大头像和小头像裁切参考分别为 `output/portraits/gem/gem-face-crop.png` 和 `gem-small-crop.png`。
- 后续按用户指定截图的构图，用同一高清原图重新裁切大、小头像，增强脸部特写，避免截图界面图标进入成品。
- 为德鲁伊珍尼（`core:gem`）替换用户确认的新头像，保留绿色兜帽、金发和额头宝石，面部参考 Gal Gadot。
- 更新 ensrick-portraits 基础游戏子模组中的 `HPL027DR.png`（58×64）和 `HPS027DR.png`（48×32）。生成原图保存于 `output/portraits/gem/`，原件和备份清单位于 `backups/portraits/gem-20270102-011122/`。
- 已核对图片尺寸并查看缩略图，未游戏内验证；需重启游戏加载资源。

## 埋设地雷与流沙陷阱：解除敌方本土生物施法限制（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/other.json` 中，两项法术的 `levels.base.battleEffects.obstacle` 均设为 `hideNative = true`。各熟练度继承该设置，敌方有战场本土生物时仍可施放，本土生物无法自动看见陷阱。
- 同步两项法术的四档说明。数量、地雷伤害和持续时间保持现有配置。已静态核对配置及引擎判定，未实机验证。

## 迪奥弗斯特：提高每日木材和矿石产量（2027-01-01）

- `courtyard:07teophrast` 的木材和矿石特长均将 `valPer20` 从3改为20，每日每种资源产量从向上取整（等级×3÷20）提高为英雄等级。
- 配置位于 `Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Teophrast.json`。`heroTexts.json` 中的“[等级/7]”说明尚未同步。已静态核对配置和引擎公式，未实机验证。

## 力量光环、寒冰魔环与亡灵杀手增强（2027-01-01）

- 力量光环（`tidesofwar:mdtAuraOfPower`）未学火系时仍增伤5%，初级、中级、专家从5%／10%／20%提高到10%／20%／40%。保留敌我双方生效和重复施放相加的规则，同步三档说明。配置位于 `Hero3Expasion1.83/Mods/tidesOfWar/content/config/spells/auraOfPower/auraOfPower.json`。
- 在 `Hero3Expasion1.83/config/spells/offensive.json` 中，寒冰魔环（`core:frostRing`）的力量系数从原版10提高到15，亡灵杀手（`core:destroyUndead`）从上一版15提高到20。两者各档固定伤害、范围和耗魔不变。
- 已静态核对配置、说明和原版数据，未实机验证。

## 毁灭之光：补记中级和专家减防增强（2027-01-01）

- 提交 `59dcf888` 中，`Hero3Expasion1.83/config/spells/timed.json` 的 `core:disruptingRay` 中级每次减防从4点提高到6点，专家从5点提高到12点。未学和初级仍为3点。专家仍作用于全体有效敌军，其他档位为单体，本场战斗内可叠加。
- 四档说明保留目标范围和持续时间，每次叠加的减防数值由魔法书动态显示，未再次调整数值。仅静态核对，未实机验证。

## 惊恐万状：中级和专家降低攻击伤害50%，持续3回合（2027-01-01）

- `Hero3Expasion1.83/Mods/NewOldSpells+/Content/config/NewOldSpells/Fear.json` 的 `newoldspells+:oh3Fear`：中级和专家的 `GENERAL_ATTACK_REDUCTION` 从继承等级值1、按施法持续时间计算，改为显式 `val: 50`、`turns: 3`。降低目标造成的近战和远程攻击伤害，不降低法术伤害。
- 四档基础速度降低100%、持续3回合的效果不变。已静态核对加载后的配置，未实机验证。

## 吸血鬼之触：提高初级至专家的吸血比例（2027-01-01）

- 吸血鬼之触（`tidesofwar:mdtVampirism`）初级土系从30%提高到40%，中级从40%提高到60%，专家从50%提高到80%。未学时仍为20%。同步更新三档法术说明。
- 在 `Hero3Expasion1.83/Mods/tidesOfWar/content/config/spells/vampirism/vampirism.json` 中调整 `LIFE_DRAIN` 的数值，保留单队施法、耗魔、持续时间和目标限制。已静态核对配置、说明和引擎计算，未实机验证。

## 大力神盾：延长中级和专家屏障持续时间（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/other.json` 中，将大力神盾（`core:forceField`）中级和专家土系的 `turnsRemaining` 从继承的2回合改为3回合。未学和初级仍持续2回合。
- 各档屏障长度和通行规则不变。已静态核对配置和引擎取值，未实机验证。

## 地动山摇：增加中级和专家的攻城次数（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/other.json` 中调整地动山摇（`core:earthquake`）的 `targetsToAttack`。未学和初级土系保持2次，中级从3次提高到4次，专家从4次提高到8次。
- 同一处城防可能被重复命中。原版中级和专家说明仍写着3处和4处，尚未同步。已静态核对配置与引擎逻辑，未实机验证。

## 流沙陷阱：增加每次施法的陷阱数量（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/other.json` 中提高流沙陷阱（`core:quicksand`）的 `patchCount`。未学或初级土系从4个提高到10个，中级从6个提高到20个，专家从8个提高到40个。
- 实际布置数量受战场可用格数限制。隐藏、触发和持续时间规则不变。已静态核对，未实机验证。

## 死亡触摸归入气系，叶卡捷琳娜初始掌握（2027-01-01）

- Courtyard 的五级死亡触摸从无系改为气系。原小数固定值按整数读取均为0，当前未学／初级／中级／专家击杀基数为力量＋1／2／3／4，基础耗魔60／60／60／30。保留单次按数量伤害，更新四档说明。
- 在叶卡捷琳娜原文件加入死亡触摸，现覆盖12个高阶气系英雄法术。配置位于 `Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/` 下的 `spells/deathGrasp.json` 和 `heroes/Ekaterina.json`。未实机验证。

## 中文魔法书动态预览：Windows x64 部署（2027-01-01）

- 已将用户提供的构建包 `53207838609`（标记提交 `3575fd6`）部署到 `Hero3Expasion1.83`。客户端包含预览中文文本。更新6个根目录程序及库、6个AI库，另52个程序文件一致；部署后64个EXE/DLL均通过包内SHA-256比对和x64架构检查。
- 保留本地配置、模组、存档及自定义 `statBoost.png`。原12个文件及哈希清单位于 `temp/deployment-backups/before-3575fd6-20270101-153314`。下方源码阶段记录保留为历史；当前已部署，未实机验收。

## 全神贯注：延长初级效果，扩大中级和专家施法范围（2027-01-01）

- NewOldSpells+ 模组的全神贯注（`newoldspells+:vigour`）初级移除 `UNTIL_ATTACK`，按回合持续。未学火系时仍在攻击后或持续回合结束时失效。
- 中级从单队改为目标格及周围一圈内的友军（`0-1`），专家从一圈改为全体符合条件的友军（`X`）。同步更新法术说明。各档仍额外攻击一次，耗魔和目标限制不变。
- 配置位于 `Hero3Expasion1.83/Mods/NewOldSpells+/Content/config/NewOldSpells/Vigour.json`。已静态核对，未实机验证。

## 屠戮成性：四档攻击力加成统一提高到 +24（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/timed.json` 中，`core:slayer` 的 `levels.none`、`basic`、`advanced`、`expert` 各自设置 `power = 24`，覆盖原版各档的 +8。引擎按熟练度读取攻击力加成，顶层 `power` 不参与这项计算。
- 保留四档 `val`（0、1、2、3）和敌军 `KING` 限制。专家仍覆盖全体符合条件的友军，其余档位仍为单队。已静态核对配置与引擎取值逻辑，未实机验证。

## 百发百中与烈火神盾（2027-01-01）

- 百发百中（`core:precision`）中级和专家气系的远程攻击力固定加成从＋6提高到＋9，未学和初级仍为＋3。中级仍作用于单队友方射手，专家仍作用于全体符合条件的友方射手。
- 补记提交 `dee49027` 中的烈火神盾（`core:fireShield`）调整。专家火系的 `range` 从单体 `"0"` 改为全体 `"X"`，覆盖符合条件的友军。其余等级仍为单体，反伤比例和持续时间规则不变。
- 两项配置均位于 `Hero3Expasion1.83/config/spells/timed.json`。已静态核对数值、范围和目标限制，未实机验证。

## 死亡波纹与亡灵杀手：提高力量系数（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/offensive.json` 中设置两项法术的顶层 `power`。死亡波纹（`core:deathRipple`）的力量系数从5提高到15，亡灵杀手（`core:destroyUndead`）从10提高到15。
- 各档固定伤害和耗魔仍取自原版 `SPTRAITS.TXT`，范围和目标限制不变。已静态核对配置与原版数据，未实机验证。

## 中文魔法书：动态法术预览第一阶段（2027-01-01，源码阶段）

- 构建补记：`1e8c6c4b2` 构建 53204175792 因 Point 类型不完整报 C2027。修复提交 `3575fd612` 补入 Point.h，同步本地补丁和检查；74个模组、40项参考值静态检查通过。独立 x64 构建 53207838609 已启动，编译结果与实机验证待确认。

- 在原说明后追加英雄当前熟练度对应的公式、基础效果或额度，保留原生右键预计伤害。支持常规直接伤害、增益、减益、治疗与复活、召唤、部分控制效果。不改变实际结算。
- 引擎客户端入口：`client/windows/CSpellWindow.cpp`，解析器：`client/windows/SpellPreview.cpp`；主仓库保存 `patches/spell-preview.patch` 和 `patches/check_spell_preview.py`。特殊复合效果未统一支持，未选目标时不承诺最终伤害或复活数量。
- 仅源码与配置静态检查，尚未编译、部署或实机验证。当前安装包不包含此功能。

## 埋设地雷：增加布雷数量并提高单颗伤害（2027-01-01）

- 在 `Hero3Expasion1.83/config/spells/other.json` 中，`core:landMine` 的 `patchCount` 按未学／初级、中级、专家火系分别从4、6、8提高到20、40、80。实际布雷数量受战场可用格数限制。
- `core:landMineTrigger` 的力量系数 `power` 从10提高到100，单颗固定伤害仍为25、50、100。已静态核对配置和引擎源码，未实机验证。

## 连珠火球与地狱烈焰：提高力量系数（2027-01-01）

- 补记提交 `b9a6bc1a` 中的两项改动：`Hero3Expasion1.83/config/spells/offensive.json` 将连珠火球（`core:fireball`）的力量系数从10提高到15，地狱烈焰（`core:inferno`）从10提高到20。
- 力量20时，每个目标的基础伤害分别增加100和200点。各档固定伤害、范围、耗魔及目标规则不变。已核对配置与原版数据，未实测。

## 蛊惑人心：提高可控制的部队生命上限（2027-01-01）

- `Hero3Expasion1.83/config/spells/timed.json` 的 `core:hypnotize`：每点力量提供的控制额度从25提高到50。未学／初级／中级／专家风系的固定加值由10／10／20／50调整为10／50／100／200。
- 以力量20、专家风系为例，不计额外加成时，能控制的整队当前总生命上限从550提高到1200。耗魔、持续时间和目标限制不变。
- 已静态核对配置与引擎判定，未做游戏内实测。

## 寻路术：降低中级与专家移动费用下限（2026-12-30）

- 用户修改 `Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skillHotA.json`：中级 `BASE_TILE_MOVEMENT_COST` 从-20改为-30，专家从-35改为-45；初级-15不变，地形费用减免25／50／75不变。
- 当前移动基准100下，普通英雄非道路直行的理论最低费用变为初级85、中级70、专家55点／格。中级旧说明70与此前参数80不一致，本次通过调整参数使其吻合；专家说明已由65更新为55。这是实际技能增强，不只是文字修订。
- 费用仍为 `max(100 + 基础费用修正, 地形费用 - 地形减免)`，并非所有地形都固定扣最低值；斜行还需乘根号2并取整，道路和额外英雄／宝物加成另算。专家飞行再取 `min(上述费用, 100)`，不会把55强制抬到100，也不会在55基础上再减一次。
- 已核对 `hota.gamebalance` 的skills注册入口及当前加载范围的最终合并配置，四类飞行／行走情形与道路共54组静态计算检查通过，参数和说明一致；同步 `LSF版本改动.md` 当前效果、历史及完整快照。本次未修改用户配置、未编译、未做实机验收。重启后在新地图／新英雄实例核验；旧存档技能bonus可能保留初始化值。

## 艾格瑞奈尔：初始领导术改为学术（2026-12-29）

- 在 `Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/S_Aegrenal.json` 中，将初始初级领导术 `leadership/basic` 替换为初级学术 `scholar/basic`；初级智慧术保留。
- 水系法术书、独立专家水系、吟唱及开场17回合、多次施法与等级成长均不变。学术传授仍受实际已学、双方技能和法术等级等规则限制，不等于初级学术能传授全部高阶法术。
- 已同步 `LSF版本改动.md` 完整快照和水系检查器；5项反向静态测试通过，未做实机验收。无需编译，重启后以新地图、新英雄实例验证；旧存档初始技能不保证自动替换。

## 庭院英雄：沃甘德西金币特长（2026-12-29）

- 用户将 `Vogundessi.json` 的金币特长 `val` 从50改为500，保留 `TIMES_HERO_LEVEL`：每日额外收入由 `50×等级` 改为 `500×等级`。
- 同步 `Mods/Courtyard/Content/config/courtyard/heroes/heroTexts.json` 的特长描述及 `LSF版本改动.md`，未改其他英雄、初始技能或收益逻辑。无需编译，静态核对通过，未进行游戏内验收；旧存档特长可能保留初始化值。

## 叶卡捷琳娜：高阶风系法术与专家风系（2026-12-29）

- 原文件 `Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Ekaterina.json` 保留和平之歌、祈祷，新增8个普通4、5级风系已学法术；另以专家级 `SPELL` 授权泰坦之箭、惊恐万状。当前11个高阶风系法术ID全部覆盖，含原有祈祷共10个实际已学法术；特殊授权不等同于普通已学集合。
- 新增 `MAGIC_SCHOOL_SKILL / spellSchool.air / val=3 / BASE_NUMBER`，无需学习风系技能，所有可施放的风系法术按专家级结算；不额外赠送其他低级法术。原有初级智慧与后勤、开场祈祷50回合、祈祷特长、和平之歌授权及野怪加入判定+4全部保留。
- 用户明确确认包含泰坦之箭：这是零耗蓝宝物法术的英雄永久授权，不要求装备宝物，仍占正常施法次数。原有法术目标、免疫等规则不变，不纳入生物能力。
- `Courtyard/mod.json` 新增 `asylum`、`newoldspells+` 直接依赖；同步 `heroTexts.json` 原说明及 `extra creatures specialty/content/config/heroes/specialtyDescriptions.json` 最终覆盖。完整清单、依赖及合并快照见 `LSF版本改动.md`。
- `python -B patches/check_ekaterina_air_magic.py` 核对清单、原有bonus、直接依赖、依赖无环及文本快照，4项内存反向静态测试通过。无需编译，重启并用新地图、新英雄实例验证；未做实机验收，旧存档不保证自动更新。

## 最近7次提交遗漏补记（2026-12-26至2026-12-29）

核对主仓库 `8b6ad54a` 至 `297d2570` 的最近7次提交和当前配置，补齐以下6组此前没有完整独立记录的功能变化；保留早期阶段历史。已记录的透视大气不重复计作新增；规则和纯文字修订不计游戏功能变化。

### 艾格瑞奈尔：高阶水系、移除夺心魔与直接依赖修复

- 提交 `e44943e4`。原英雄文件 `Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/S_Aegrenal.json` 新增高阶水系法术和独立专家水系bonus；保留吟唱、开场17回合及每15级增加施法次数的成长。
- 初版曾纳入三种召唤夺心魔，随后按用户要求全部移除，最终为除夺心魔外的12个高阶水系法术ID：10个实际已学（含吟唱）加2个特殊授权（双镜像、惊恐万状）。不含生物能力，不额外赠送低级水系法术。
- 修正把传递依赖误当引用权限的检查器错误：`preserve/mod.json` 新增 `hota.cove`、`tartarus`、`courtyard`、`newoldspells+` 直接依赖，原有依赖保留；撤销仅为夺心魔宝物版增加的 `hota.artifacts` 直接依赖。
- 描述、快照和 `patches/check_aegrenal_water_magic.py` 已同步，4项反向静态测试通过；无需编译，未做实机验收。

### 加布里埃尔：补记最初的高阶土系改动

- 提交 `297d2570`。原英雄文件 `Hero3Expasion1.83/Mods/cathedral/Content/config/cathedral/heroes/Sveneld.json` 保留迟缓大法，新增9个普通4、5级土系已学法术，另授权惊恐万状、流星火雨魔杖；共11个高阶土系ID，含迟缓大法共10个实际已学法术。
- 新增无技能前置的专家土系bonus；保留敌方幸运-2、圣灵佑佐伤害成长、全体吸血鬼化特长、开场圣灵佑佐与吸血鬼化各50回合。魔杖版仍为英雄永久授权，不需要宝物，也未设置宝物的8次充能限制。
- `cathedral/mod.json` 保留 `newoldspells+`，新增法术所需的 `tidesofwar`，后续符文技能再新增 `hota.bulwark` 直接依赖。此前日志只写初级土系改符文，漏记高阶法术与专家土系的新增过程；初始技能最终状态见后面的专门条目。
- 描述、tooltip、快照和 `patches/check_gabriel_earth_magic.py` 已同步，当前5项反向静态测试通过；无需编译，未做实机验收。

### 罗兰德：升级目标改为骑士，加入骑兵来源

- 提交 `3b57d43f`，主文件 `Hero3Expasion1.83/config/heroes/special.json`。四项升级目标由 `core:cavalier`（骑兵）改为 `core:champion`（骑士），并新增骑兵到骑士；最终可将僧侣、祭司、剑士、十字军和骑兵升级为骑士。
- 原兵种特长仍以骑兵为基础覆盖骑兵、骑士及后续升级形态，速度+1保留；仍按升级差价规则收费。两处描述覆盖已同步，纯名称修订不另外计能力新增。

### 吟唱：解除特殊标记与分档增强

- 提交 `8b6ad54a`、`4d82642a`，文件 `Hero3Expasion1.83/Mods/preserve/content/config/preserve/NewOldSpells/choir.json`。`flags.special` 从true改为false，不再受特殊法术的普通学习／施放限制；默认行会出现率仍为0，不等于自动在行会出现。
- 普通／初级／中级／专家分别增加全体士气与幸运1／2／3／4点，使己方英雄施法固定减耗5／6／7／8点；各档自身耗蓝为0，保留永久持续和 `cumulative=false`，实际士气、幸运仍受上下限与目标限制约束。
- 早期“各档统一+1、减耗5”是2026-09-20阶段记录，不代表现在；经用户确认，本次仅更正 `LSF版本改动.md` 当前效果、说明及快照，不修改法术。学术传授仍须实际已学且满足双方技能与等级条件。

### 迟缓秘法：解除特殊法术标记

- 提交 `8b6ad54a`，文件 `Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/spellsPavilion/specSlow.json`。法术 `new pavilion.new pavillion:specialSlowPav` 的 `flags.special` 从true改为false，其余内容在该提交中仅整理格式，语义不变。
- 不会自动把仅有 `SPELL` 授权的英雄变成实际已学，也不保证任意英雄可以用学术传授。

### 妖精呼唤：召唤单位战后保留

- 提交 `cfd257a6`，文件 `Hero3Expasion1.83/Mods/tidesOfWar/content/config/spells/extraEffect/con01eff.json`。内部生物能力 `tidesofwar:con01eff` 的 `core:summon.permanent` 从false改为true，目标仍为妖精 `tidesofwar:nwCon01`；数量、费用等不变。
- 配置意图为召唤单位战后保留；不是英雄通用高阶法术。本次只核对提交与当前文件，不新增实机验证结论。

### 二进制替换来源（不另计新功能）

- 提交 `3b57d43f` 还替换了12个EXE/DLL，用户确认属于此前编译更新的“透视大气显示加点建筑”功能，不重复算作新引擎功能。本次未重新编译、部署或复核对应构建号／哈希，不编造新的运行验收结论。

## 加布里埃尔：初级土系改为初级符文学（2026-12-29）

- 在 `Hero3Expasion1.83/Mods/cathedral/Content/config/cathedral/heroes/Sveneld.json` 中，将初始初级土系魔法替换为初级符文学（`hota.bulwark:runes`）；初级智慧术保留。
- 保留已有独立专家土系bonus、全部高阶土系法术和原有特长；未调整流星火雨魔杖授权。专家土系效果不依赖技能栏中的土系魔法。
- `cathedral/mod.json` 新增 `hota.bulwark` 直接依赖以解析符文技能；确认技能已注册、依赖图无环。同步版本文档快照和检查器，5项反向静态测试通过；未做游戏内实测。
- 无需编译。重启后以新地图、新英雄实例验证；旧存档已初始化的初始技能不保证随配置自动替换。

## 透视大气：全气系等级访问过滤修复（2026-12-27）

- 修复上一版仅在建筑属于当前法术等级揭示列表时才计算隐藏标记的问题：无气系、初级、中级、专家均按施法英雄的访问状态隐藏已访问属性建筑箭头。
- 隐藏标记独立于揭示范围；不扩大低等级法术对迷雾中未访问建筑的揭示能力，不改变建筑本体或普通世界总览。
- 增加四档法术等级、探开状态及访问状态组合的静态回归检查，6项静态检查通过。提交 `e37728e16`，独立 x64 构建 `52235857602`；2026-12-27已部署其下载包，64个程序及依赖文件通过 x64 PE 与 SHA256 校验，2038项配置及图标保持不变。备份：`temp/deployment-backups/before-e37728e-20261227-231956`。游戏内验收待进行。

## 透视大气：隐藏已访问属性建筑箭头（2026-12-25）

- 引擎源码调整：按施法英雄的 `wasVisited(hero)` 判定，隐藏其已访问的11类属性建筑箭头；其他英雄仍可显示自己未访问的建筑。只改变透视法术视图的图标，不隐藏建筑本体，不改变普通世界总览。
- 服务器发送临时隐藏标记，客户端同时过滤迷雾中的附加图标和已探开区域的普通图标。两端共用建筑类型清单，保留可选模组未加载时的容错；宝物、英雄、城镇等其他图标规则不变。
- `ObjectPosInfo` 增加临时网络字段，客户端和服务器必须使用同一次新版构建；未新增地图或英雄存档字段。源码静态契约检查通过。
- 部署补记（2026-12-26）：提交 `0961a69c2`，独立 x64 构建 `51907259564` 成功。已应用下载包中的64个程序及依赖文件，全部通过 x64 PE 类型与 SHA256 核对；2038项配置和箭头图标保持原样。旧程序备份在 `temp/deployment-backups/before-0961a69-20261226-010024`，含替换清单；游戏内验收待进行。

## 女巫小屋：学习或升级技能（2026-11-26）

- 修改 `Hero3Expasion1.83/config/objects/witchHut.json`：未掌握教授技能且有空技能槽时学习初级；已有初级升中级，已有中级升高级，已有高级保持不变。升级已有技能不要求空技能槽。
- 使用引擎现有的技能等级增量奖励和 `visitMode: hero`，每名英雄在同一座小屋只能成功学习或升级一次；不同英雄分别计算，不同小屋分别计算。保留原有技能抽取及模组允许拒绝学习的设置。
- 仅修改配置，无需编译。需退出并重启游戏；已有存档的小屋可能保留已初始化的旧配置，建议新开地图验证。配置与规则静态检查通过，游戏内验收待进行。

## 近期配置更新补记（2026-11-08 至 2026-11-12）

本节按 2026-11-12 当前文件及最近提交核对补录。以下均为配置或图片资源修改，无需重新编译；除特别注明的用户反馈外，静态检查通过不代表游戏内验收通过，已有存档中的英雄和建筑可能保留初始化时的配置。

### 凯瑟琳：十字军升级

- 保留剑士及十字军的原有兵种特长，新增将枪兵、戟兵、弓箭手、神射手、剑士升级为十字军的五项 `SPECIAL_UPGRADE`；升级按现有机制支付费用。
- `config/heroes/special.json` 中凯瑟琳的 `special` 改为 `false`，取消特殊英雄默认限制；地图禁用和酒馆可用性仍受地图规则影响。
- 主配置：`Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/castle.json`。对应提交 `61910a66`；集中描述更正已在后文单独记录。

### 珍妮：双倍防御成长、全军再生与药剂

- 在 `Mods/extra creatures specialty/content/config/heroes/rampart.json` 中为 `core:gem` 保留标准急救术特长，新增防御术双倍成长：`GENERAL_DAMAGE_REDUCTION`、`damageTypeAll`、`val: 20`、`PERCENT_TO_TARGET_TYPE`，仅放大 `SECONDARY_SKILL` 来源的基础减伤，按 `TIMES_HERO_LEVEL` 成长；需要学会防御术，不是每级直接增加20个百分点减伤。
- 专家防御术基础15%，10级理论减伤45%，20级75%，30级105%；本次未额外增加成长封顶，超过100%后的伤害结算不可解释为回血。
- 新增全军 `HP_REGENERATION: 50`：各队每回合首次轮到行动前恢复存活个体的伤势，不复活阵亡数量。
- 永久授予8种战斗药剂：`courtyard:regenerationPotion`、`weaponPoisonPotion`、`dragonPotion`、`toughnessPotion`、`etheralPotion`、`immortalPotion`、`icePotion`、`invPotion`。当前各项 `SPELL.val` 均为 `3`，按专家／纯化等级施放，不要求携带消耗型药剂，无药剂道具次数限制，仍占正常施法机会并遵守目标限制；未加入未注册的耐力药水或内部药剂供应能力。
- 曾尝试给珍妮帐篷添加 `smellingSalts` 复活治疗，并限制普通 `HEALER` 优先级；用户反馈无效后，已删除两项帐篷 bonus、普通帐篷限制及对应说明，不应将当前版本记作“珍妮帐篷可以复活”。
- 特长名称为“钢板与急救”，最终描述位于 `content/config/heroes/specialtyDescriptions.json`；未改变其他急救术特长英雄。当前描述未明确写出8种药剂全部为纯化级，以上述实际 `val: 3` 为准。对应提交 `7bc983db`。

### 艾瑞莎：补齐初始魔法书

- 文件：`Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft15_elrisa.json`，英雄 `fairy:ftO_Elrisa`。
- 原55项魔法书补入9项：`core:summonBoat`、`core:scuttleBoat`、`core:visions`、`core:viewEarth`、`core:disguise`、`core:viewAir`、`core:forceField`、`courtyard:quagmire`、`courtyard:immolationCurse`，现共64项；明确排除英雄专属隐形 `fairy:heroBansheeInvisibility`。
- 保留原有力量光环及其他法术，也未移除原名单中的4级反戈一击、5级牺牲。不是把全部低级药剂、符文、魔杖和内部触发效果一并加入。
- 遗漏原因：手工名单未覆盖冒险法术，且旧对照表混淆了 `forceField` 与 `counterstrike`、`quagmire` 与 `mdtBind`、持续灼烧献祭与原版牺牲。法术ID、重复项和模组依赖核对通过；本次补齐包含于 `138763f2`。

### 禁林学者小屋：随机三选一

- 文件：`Hero3Expasion1.83/Mods/preserve/content/config/preserve/town.json`，建筑 `special1.configuration`。
- 将原单一随机技能改为依次抽取 `skill01`、`skill02`、`skill03`，仍从气系、水系、土系、寻路、幸运、魔力、智力、学术、神秘术这9种技能中选择；后两个变量通过 `noneOf` 排除前面结果，保证3种不同。
- 配置三项独立奖励，保留每项1000金币费用、足额金币检查、可学习技能检查及已学技能过滤；保留 `visitMode: hero`、`selectMode: selectPlayer` 和可拒绝，删除旧 `@gainedSkill` 的 `visitLimiter`，每位英雄在每间小屋只能选择学习一次。
- 抽取在小屋初始化时确定，不会随来访英雄重抽；已学技能被过滤后可能只显示1至2项，金币不足或技能栏已满时不能购买。建筑、选择、已访问及无可用课程提示已更新。
- JSON与抽取结构检查通过，504种有序抽取对应84种不同技能组合；尚未实机验证，也未迁移旧存档中的建筑配置。对应提交 `498be78f`。

### 蕾娜塔：灵魂战栗与特长图标

- 主文件：`Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json`，英雄 `preserve:p_renata`，当前特长名“灵魂战栗”。
- 开场法术改为大难临头 `misfortune` 与悲痛欲绝 `sorrow`；两项均设置 `val: 50` 表示持续50回合，并显式设置 `addInfo: 3` 表示专家级，对符合条件的敌方全体分别提供幸运-8、士气-8，最终数值受其他加成、免疫和全局上下限影响。
- 修正公共 `specialty.base.addInfo: creature.dreadKnight` 被开场法术继承的问题：开场法术需要数字等级，不能把该兵种字符串当成未指定等级。用户截图曾显示敌方最终士气-1，与基础士气+1叠加普通级悲痛欲绝-2相符；显式等级修复后的游戏内结果仍待验证。
- `bind` 与 `bind2` 同步授权 `misfortune`、`sorrow`，`SPELL.val` 均为3；初始魔法书同步替换欢欣鼓舞。保留黑骑士系强化及骑士系转恐怖骑士能力，更新特长名称、description与tooltip。
- 复用灵魂烈焰原法术图案，等比例生成 `Mods/preserve/content/Sprites/preserve/heroes/renata/soulConflagration32.png` 和 `soulConflagration44.png`，分别用于大小特长图标；资源放在禁林模组本地，不增加跨模组图片依赖，不改变灵魂烈焰法术或英雄特长效果。
- 配置、开场等级继承和资源尺寸检查通过，尚未实机验收。对应提交 `498be78f`。

### 全局士气与幸运上限

- 文件：`Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json` 的 `settings.combat`，对应提交 `56be0335`。
- 正士气、正幸运概率表均为 `[1,2,3,4,5,6,7,8,9,10,11,24]`，负士气、负幸运概率表均为 `[2,4,6,8,10,12,14,16,18,20,22,24]`；骰子大小均为24，偏置参数均为8。
- 由概率表长度将有效士气、幸运范围扩展至-12至+12；第12档对应24/24的判定概率。此项对全局生效，不只影响某位英雄；实际属性仍先合并法术、英雄、部队等来源再受上下限限制。未改动既有四种士气／幸运法术的2／4／8增减值。

## 中文存档名回填乱码修复（2026-11-08）

- 部署更新：Actions `42463657558` 已成功编译打包，引擎提交 `acc433e1e` 已应用到游戏目录；64个EXE/DLL的SHA-256及x64类型校验通过，12项关键资源完整备份且保持不变，未修改存档。备份位于 `temp/deployment-backups/before-acc433e-20261108-015649`。游戏内中文名称回填仍待验证；当前生产工作流未启用完整单元测试目标，不能将新增 `TextOperationsTest` 记为已执行通过。下方“尚未编译部署”为修复初始记录，现由本条更新状态。

- 修正引擎 `client/lobby/SelectionTab.cpp`：选择存档后，将文件名填回保存输入框时，使用 `TextOperations::filesystemPathToUtf8(filename.stem())`，避免 Windows 本地编码被当成 UTF-8 显示。
- 新增 `test/TextOperationsTest.cpp` 并注册到测试目标，覆盖中文、英文、混合字符、文件名中间带点及 Windows 原生宽字符路径；不改变存档格式或已有存档文件。
- 源码位于被忽略的 `temp/vcmi-source-1.7.4`，可迁移补丁保存在 `patches/save-name-utf8.patch`。本机缺少 CMake/MSVC，初始仅完成源码检查；后续已通过上述 Actions 构建并部署，当前状态为“已编译部署、完整单元测试及游戏内验证待完成”。

## 英雄初始魔法书：埃尔斯佩思（2026-11-05）

- 加载日志发现跨模组法术引用缺少依赖：原英雄文件保留20个已有依赖可访问的法术，完整27项移至 `extra creatures specialty/content/config/heroes/pavilion.json` 的 `spellbook#override`，由覆盖模组的依赖解析。
- 同时修复专家透视大气的两项跨模组建筑引用：移至覆盖模组新文件 `config/spells/viewAirStatBuildings.json`，补充 `hota.mapobjects` 依赖，避免由 `core` 直接引用模组对象。
- 最终27项法术完整性、所有跨模组引用的直接依赖、20项基础法术及9+2建筑筛选检查通过；需重启游戏验证实际加载。

- `Elspeth.json` 新增顶层 `spellbook`，写入当前启用模组中27个英雄可用火系法术（原版18个、模组9个），使这些法术成为已学法术，可在满足学术和智慧条件时传授。
- 包含多系火系法术、透视之眼和召唤支援；保留原有全部火系施法权限及专家火系特长。
- 排除11个生物能力或 `flags.special` 内部法术，包括魔杖效果、火墙/地雷触发伤害等。
- 按实际用户目录的75个已启用模组检查注册文件；审计脚本和详细来源报告位于 `temp/audit_fire_spellbook.py`、`temp/fire-spellbook-audit.json`。
- JSON解析、ID去重和清单一致性检查通过；尚未实机验证。只影响按英雄定义新生成的英雄，现有存档不会自动补齐，地图自定义魔法书也可能覆盖默认值。

本日志改为按系统模块维护。旧的 1-18 号记录不再作为单独流水尾巴保留，而是拆入对应模块；每条历史记录仍保留原编号、日期、涉及文件和关键细节。

## 地图交互、编译部署与维护补记

本节按功能整理截至 2026-11-03 的近期改动。下方已有分类记录和历史记录完整保留；“已编译、已部署”不代表已完成游戏内回归测试。

### 学术经验传授

部署补记（2026-11-06）：独立 x64 构建 `42180943003` 成功，源码提交 `67cc593b2`，包含每日背包宝物与学术经验传授。25 项源码/资源检查及三个 C++ 策略/布局检查在 Actions 中通过。已部署 64 个程序/依赖文件，逐一核对构建包哈希和 x64 PE 类型；中英文各 86 条功能文本匹配，原有文本保留。本地学术传法上限 3/4/5 保留，只合并核心技能经验传授说明并校正 Tides of War 描述，未改变其原有经验光环。10 项受保护配置和图标哈希与部署前一致。备份位于 `temp/deployment-backups/before-67cc593-20261106-004813`，含清单；当前已编译部署，实际游戏内回归仍待进行。旧存档已有学术可按新流程触发，但薇奥拉新增特长仍不自动迁移到已初始化英雄。

2026-11-06：完成“将学生总经验补到老师总经验的一定比例”的引擎实现，尚未编译部署。

- 同一玩家的两个英雄之间，严格由等级较高者作为老师；只读取老师的学术等级，初级 20%、中级 40%、专家 80%。目标经验向下取整，实际发放为目标减学生现有经验；已经达到目标则不发放，不扣老师经验，同等级不传授。
- 不要求学生有学术、智慧或魔法书，不对本次传授额外乘学习及经验光环，不额外复制指挥官经验；保留原有传法与其他来源的英雄/指挥官经验行为。遵守地图与引擎等级上限，已达上限不反复弹出无法升级提示。
- 地图交换窗口关闭后，或城镇访问奖励处理完成后，由单玩家延迟查询结算；驻守与访问英雄互换也覆盖。延迟查询保存实例 ID 并重新校验对象和归属，不改普通驻军/NPC窗口，不向盟友或敌方英雄传授经验。
- 复用正常经验同步与连续升级查询；纯计算单独放在 `server/processors/ScholarExperiencePolicy.h`，使用防溢出的 64 位整数计算。无需新增师生历史记录、bonus 编号或网络包，重复相遇及存读档由学生当前总经验自然防重。
- 新引擎下旧存档中已有学术的英雄可在相遇时使用，无需重新初始化英雄。中文技能描述在 `Mods/tidesOfWar/content/config/skills/scholar.json` 更新，保留符文学前提与专家 `xpAura`；配套中英文传授提示已添加。
- 9 项新增静态检查通过，C++ 数值策略测试已接入独立 x64 工作流但尚未运行；实际查询栈、连续升级、城镇奖励、盟友隔离、光环/指挥官及存读档仍待完整构建后实机回归。未推送或启动编译。

### 英雄特长静态描述更正

2026-11-08：按当前74个实际加载模组、452个英雄合并定义，集中更正175个英雄描述；不引入模板变量，不改引擎或实际技能数值。

- 121处通用兵种成长由描述20%改为实际40%；金尔、博伊德按显式stepSize改为10%，不是40%。46处辅助技能特长由每级5%改为实际每级10%的相对成长。
- 补全亚撒利雅的蛇类系数9与沙蛇额外通用特长叠加、萨蒙特木乃伊速度+4、德肯和格鲁的潮汐新增升级目标、叶卡捷琳娜开场全体祈祷50回合及野怪加入判定+4。
- 哈内斯特改写为当前干扰术10%/20%/30%的基础效果和每英雄等级10%的相对增强，保留自身抵消修正说明，删除旧的固定15%及每两级加1%说法。
- 文本集中于 `Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/specialtyDescriptions.json`，在该模组heroes列表最后加载，避免被旧文本覆盖；保留原始文件和已有未提交修改。
- 修改前后对比确认452个英雄的非描述字段、全局设置及辅助技能定义均未改变；175条最终显示文本逐条匹配，本轮已确认数值不符剩余0项。地图自定义、旧存档实例和任意复杂特长的完整运行时效果不在本次静态校验范围内。无需编译，重启游戏加载；尚未实机检查文本排版。

### 每日背包宝物与薇奥拉

部署更新（2026-11-06）：Actions `42177684899` 的引擎提交 `83cda461f` 已成功完成独立 x64 编译、每日宝物/右键预览检查和 C++ 策略测试。已应用该包的 64 个 EXE/DLL，SHA-256 与 x64 PE 类型全部校验通过；保留当前薇奥拉配置、其他模组修改和图标。中英文各 85 条预览键与包内一致，10 项关键资源备份并保持原样。备份位于 `temp/deployment-backups/before-83cda46-20261106-001040`。此前“尚未编译部署”的状态现已更新为“已编译部署、游戏内行为待验收”；未修改存档，旧存档中已初始化英雄的新增特长仍需另行处理。

2026-11-05：将原先“附近生成地图宝物”改为“每天直接向背包发一件随机宝物”。当前完成源码、配置与静态检查，尚未编译部署。

- 使用已有自定义 bonus 注册机制，新增 `DAILY_RANDOM_ARTIFACT`，不修改内置 bonus 编号或网络包格式。`val` 表示每日件数，聚合后有每英雄每日 100 件的防异常上限；薇奥拉配置为 1。
- 服务端在全局换日、物体每日处理结束后发放，从第二天起生效。正常驻防、访问城镇和乘船的自有英雄可获得，监狱和酒馆候选英雄不参与。先快照数量，再按英雄实例 ID 排序，避免本轮获得的宝物递归增加收益。
- 按用户要求忽略地图禁用列表，允许普通组合宝物；排除 SPECIAL 类特殊物品和战争机器。普通卷轴为明确例外，会绑定有效的 1-5 级非特殊、非生物能力的英雄法术；不存在有效法术时不生成无效卷轴。剧情物品若被模组错误标为普通类，无法自动识别。
- 复用 `giveHeroNewArtifact` / `giveHeroNewScroll` 和 `NewArtifact`，明确指定背包，不自动装备或覆盖物品。背包满、候选池为空时跳过，不补发，不触发空池返回圣杯的旧逻辑。
- 薇奥拉 `asylum:k_viola` 的追加配置位于 `Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/spellHero.json`，保留 `hypnotize` 的 `val: 10`。定义位于同模组 `content/config/bonuses/dailyArtifacts.json`，已注册到 `mod.json`；其他既有改动保留。
- 当前 4dd431c 程序能读取自定义 bonus，但没有每日发放处理，须编译新引擎后才生效。旧存档中已初始化英雄不会因重载自动补上能力，应新开地图或另行审核迁移，不可调用初始化函数重置旧英雄。
- 新增 9 项源码/配置检查通过，原有 7 项预览检查仍通过。C++ 策略测试已接入独立 x64 工作流，尚未编译运行；完整构建与游戏内回归仍待完成。

### 透视大气与属性建筑图标

- 专家级透视大气在原有宝物、英雄、城镇之外，增加 11 类建筑：佣兵营地、马力特塔、占星轴、真理花园、竞技场、启迪图书馆、战争学院、魔法学校、学者，以及模组的魔法竞技场与占卜小屋。高级及以下范围不随本次修改扩大。
- 游戏配置位置：`Hero3Expasion1.83/config/spells/adventure.json`。按物体类型显示，学者、占卜小屋等并不保证每一个实例都提供主属性奖励。
- 引擎增加独立属性建筑图标，资源位置：`Hero3Expasion1.83/Mods/vcmi/Content/Sprites/mapView/statBoost.png`；图标缺失时回退为中立宝物图标。保留原有图标索引，避免影响其他透视标记。
- 源码提交：独立引擎仓库 `c21ade8df`。相关实现位于 `client/mapView/MapRendererContext*`、`MapViewCache*`，生成脚本为 `CI/generate_stat_boost_icon.ps1`。可选模组物体采用可选标识符查找。
- 后续部署保留游戏目录内现有的自定义箭头图标，没有用构建包中的旧版图标覆盖。

### 右键地图物体详细预览

部署补记（2026-11-04）：GitHub Actions 运行 `41791162749` 已成功完成独立 x64 编译、源码/资源回归检查、C++ 布局测试及打包，源码提交为 `4dd431c45`。本地已部署该构建的 64 个 EXE/DLL，逐一校验 SHA-256 与 x64 PE 类型；中英文各合并新增 52 条文本，共核对每种语言 85 条预览键，旧翻译全部保留。作弊配置、透视物体列表、设置 schema、设置控件和自定义箭头图标均与备份一致。替换前备份：`temp/deployment-backups/before-4dd431c-20261104-003155`，附 `backup-manifest.csv`。本条更新此前构建被禁用的状态：现已编译并部署，但尚未完成实际游戏内回归，不代表所有物体显示和交互均已验收。

修复补记（2026-11-03，源码修改，尚未重新编译部署）：初版提前返回并替换原生右键窗口，导致原有说明、组件和城镇面板丢失。现改为先构造完整原生窗口，再附加详情区域；空间不足时保留原生窗口。补充全部奖励事件分类、当前英雄数值上下文、卷轴与扣除项、特殊加成配置、移动/魔法值规则及重置信息；空事件列表不再解释为“无奖励”。新增源码/翻译回归检查与 C++ 布局边界测试，并接入独立 x64 工作流。下述 `100883de` 是旧版部署，不包含本次修复；当前游戏程序仍需新构建替换。经验与验收规则见根目录 `agent.md`。

二次审查：将详情生成拆入 `ObjectPreview.cpp`，与原生弹窗组合及几何计算分离；组合窗口统一处理拖拽关闭，避免内嵌城镇窗口关闭非栈顶窗口；运行中分辨率变化重新布局，无英雄时不再把按英雄记录的访问状态误报为未访问。保留旧有 BattleAI 修复，不混入尚未提交的图标修改。配置预览仍不是完整的可领取性模拟，特殊 bonus 展示可序列化配置，超过深度限制的嵌套条件明确提示不能完整展开。

上传与构建状态：引擎修复提交 `4dd431c45` 已推送至 `CanadaWorker2025/vcmi` 的 `fix/magic-fader-battle-ai-1.7.4` 分支；文档提交 `2a5d6600` 已推送主游戏仓库。本地 7 项源码/资源检查通过，C++ 布局测试已接入工作流但未执行。尝试启动独立 x64 构建时，GitHub 返回 HTTP 422：`Actions has been disabled for this repository`。仓库 Actions 权限查询为 enabled，工作流为 active；显式启用接口返回 204 后重新调度仍失败。尚未成功创建此次编译任务，不能标记为编译成功或已部署。

- 新增只读详细预览：城镇法术、大学技能、先知任务条件与奖励，以及使用通用奖励机制的宝箱等物体内容；不支持的物体仍走原来的右键窗口。
- 城镇读取本局实际生成的法术，区分已建和未建魔法行会；先知及奖励物体显示已实现的条件、奖励选项、守卫与访问状态。复杂模组的特殊条件、额外效果尚未全部展开，不能视为完整的奖励解释器。
- 仅在单人类玩家且物体可见时启用，不要求侦察术。新增冒险选项 `adventure.detailedObjectPreview`，默认开启，可在设置中关闭。
- 预览采用带滚动的文本窗口，不调用访问、发奖或随机生成流程；没有新增存档或网络序列化字段。核心实现位于独立引擎仓库 `client/windows/InfoWindows.cpp`，说明文档为 `docs/players/Object_Preview.md`。
- 源码提交：`a2d42de74`；主游戏仓库部署提交：`100883de`。同时补充中英文各 33 条预览文本、设置 schema 和冒险选项控件。
- 待游戏内验证：城镇实际法术与预览一致性、各类奖励与任务显示、长文本滚动、小分辨率布局，以及关闭开关后的原始右键行为。

### 独立编译与本地部署

- 新增独立工作流 `.github/workflows/msvc-x64-only.yml`，名称为 `Build MSVC x64 Only`，用于仅构建 Windows x64，避免每次启动完整多平台矩阵。引擎提交：`1d542bfc7`。
- 引擎仍沿用 `fix/magic-fader-battle-ai-1.7.4` 分支，保留此前 BattleAI 法术限制修复；本节新增功能不是重新切换到上游 develop。
- 本次 x64 构建运行编号：`41335105647`，构建源码为 `a2d42de74`，产物已下载并部署到 `Hero3Expasion1.83`。
- 部署时校验了构建包对应的 64 个 EXE/DLL 文件；配置采用合并方式补充预览字段与文本，保留原有翻译、透视物体列表和作弊配置。Git 提交只记录其中实际变化的文件，不代表所有校验文件均发生内容变化。
- 替换前备份位置：`temp/deployment-backups/before-a2d42de-20261102-055612`，含文件清单 `backup-manifest.csv`。该备份位于忽略目录，不会随普通 clone 下载。
- 当前状态：编译成功、文件替换及静态一致性检查完成；尚未记录实际游戏内回归通过，仍需验证透视与右键预览表现。

### 作弊配置与游戏迁移说明

- `Hero3Expasion1.83/config/cheats.json` 将发宝物命令 `giveArtifacts` 与直接胜利命令 `victory` 放入 `localCheats`，沿用本地执行、不进入常规作弊登记分支的方式；已有作弊标记不会因此被清除。
- 发宝物别名包括 `vcmiartifacts`、`vcmiforgeofnoldorking`；胜利别名包括 `vcmiwin`、`vcmisilmaril`、`nwcredpill`、`nwctrojanrabbit`。此项是配置修改，不要求重新编译引擎。
- 根目录 `README.md` 补充下载、启动和迁移说明。入口为 `Hero3Expasion1.83/VCMI_launcher.exe`；仓库内的 `My Games/vcmi` 与 Windows 用户文档中的实际存档目录不是同一个位置。
- README 列出三个被 Git 忽略、需要另行取得并放回原路径的资源：`Hero3Expasion1.83/Data/H3bitmap.lod`、`Hero3Expasion1.83/Data/Heroes3.vid`、`Hero3Expasion1.83/Mods/new-menu/Content/video/preserveEnd.bik`。文档说明补齐方式，不表示附件已经上传。
- 主游戏仓库与 `temp/vcmi-source-1.7.4` 内的独立引擎仓库分开维护；仅 clone 主游戏仓库不会同时取得被忽略的引擎源码、构建缓存和部署备份。

### 规划边界

- 根目录 `plan.md` 记录透视图标、右键预览、每日随机宝物三项功能及验证安排。
- “英雄每天在身旁随机生成宝物”的 bonus 仍处于规划阶段，没有作为已实现特技交付。
- “传送至可选友军身旁”的魔法仅讨论可行性，本次未新增法术或修改传送逻辑。

## 2026-08 至 2026-09 分类补记

本节补录 `df8983f9`（2026-07-20）之后至 `659ed492`（2026-09-20）的已提交改动。记录按系统分类整理，不替换下方已有历史。

### 英雄特长与可用性

#### 爱丽丝、加布里埃尔与亚撒利雅

来源提交：`b9376775`（2026-08-02）

涉及文件：
- [Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/AliceCourt.json](Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/AliceCourt.json)
- [Hero3Expasion1.83/Mods/cathedral/Content/config/cathedral/classes/cthbishop.json](Hero3Expasion1.83/Mods/cathedral/Content/config/cathedral/classes/cthbishop.json)
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/cathedral.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/cathedral.json>)
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/courtyard.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/courtyard.json>)
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/pavilion.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/pavilion.json>)

改动记录：
- 爱丽丝 `special` 从 `true` 改为 `false`，允许进入常规英雄池；原英雄文件未直接重写特长，新增效果继续由 `extra creatures specialty` 覆盖层提供。
- 爱丽丝开场为己方全体释放魔法神镜，配置持续 `50` 回合。
- 爱丽丝强化女战士/女武神、彩虹女神/极光女神、女祭司/女术士及其升级形态：生命 `+20`、攻击 `+20`、防御 `+20`、杀伤 `+10`、速度 `+3`。
- 主教职业的 `scholar` 学习权重从 `0` 改为 `1`，该职业现在可以随机学到学术。
- 加布里埃尔增加敌方幸运 `-2`，并开场为己方全体释放吸血鬼化，持续 `50` 回合。
- 亚撒利雅所有已列入的蛇类目标，攻防成长参数从 `2` 提高到 `9`，固定速度加成从 `+1` 提高到 `+2`；覆盖沙蛇、飞蛇、娜迦、各模组羽蛇、海蛇与利维坦等目标及升级形态。

注意：
- 亚撒利雅描述在该提交中仍写“速度+1”，与实际 `val: 2` 不一致，属于待同步文本。

#### 埃莉娜与英雄可用版隐形

来源提交：`f51e1724`（2026-08-02）

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json)
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/spells/heroBansheeInvisibility.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/spells/heroBansheeInvisibility.json)
- [Hero3Expasion1.83/Mods/Fairy/mod.json](Hero3Expasion1.83/Mods/Fairy/mod.json)

改动记录：
- 埃莉娜法术书加入 `courtyard:deathGrasp` 和 `heroBansheeInvisibility`。
- 埃莉娜保留外交特长，并注册 `specialSlowPav` 的英雄法术加成。
- 新增英雄可用版“隐形”：可选择任意非战争机器单位，持续 `3` 回合或直到主动攻击。
- 隐形期间配置 `INVINCIBLE`、近战/远程伤害减免 `100%`、法术伤害减免 `100%`、攻击不受反击。
- `Fairy/mod.json` 已将新法术文件加入 `spells` 加载列表。

#### 叶卡捷琳娜外交与开场祈祷

来源提交：`0fdf143e`（2026-08-09）

涉及文件：
- [Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Ekaterina.json](Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Ekaterina.json)

改动记录：
- 增加 `WANDERING_CREATURES_JOIN_BONUS`，基础值为 `4`。
- 开场群体祈祷持续时间从 `10` 提高到 `50` 回合。
- 原有和平之歌和祈祷相关特长配置保留。

#### 诺曼的毁灭之球效果

来源提交：`12be5fe6`、`ae2a7980`（2026-09-14）

涉及文件：
- [Hero3Expasion1.83/Mods/Deathvalley/Content/config/deathvalley/heroes/M_norman.json](Hero3Expasion1.83/Mods/Deathvalley/Content/config/deathvalley/heroes/M_norman.json)

改动记录：
- 在原丧心病狂法术特长上增加两组 `NEGATE_ALL_NATURAL_IMMUNITIES`，分别覆盖战场普通免疫和敌方英雄侧免疫。
- 增加战场范围的 `MAGIC_RESISTANCE = 0` 与 `SPELL_RESISTANCE_AURA = 0`，按 `INDEPENDENT_MIN` 清除魔法抗性和抗魔光环。
- 特长名称更新为“毁灭丧心”，描述明确不能突破法术自身的 `absolute` 绝对目标限制。

#### 加布里埃尔追加圣灵佑佐

来源提交：`7fb29ac2`（2026-09-20）

涉及文件：
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/cathedral.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/cathedral.json>)

改动记录：
- 在原全体吸血鬼化基础上追加开场全体圣灵佑佐，两种法术均持续 `50` 回合。
- 增加随英雄等级和兵种等级成长的圣灵佑佐伤害加成，参数为 `GENERAL_DAMAGE_PREMY val: 10`。
- 保留敌方幸运 `-2`，特长名称更新为“圣灵血鬼”。

#### 艾格瑞奈尔多次施法

来源提交：`5f3feea3`（2026-09-20）

涉及文件：
- [Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/S_Aegrenal.json](Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/S_Aegrenal.json)

改动记录：
- `special` 从 `true` 改为 `false`，允许进入常规英雄池。
- 开场吟唱持续时间从 `7` 提高到 `17` 回合。
- 增加 `HERO_SPELL_CASTS_PER_COMBAT_TURN +1`，使基础每回合施法次数提高到 `2`。
- 再增加按英雄等级成长的同类 bonus，`stepSize: 15`，每满 `15` 级再增加一次施法次数，不设上限。
- 描述同步为“每回合可施放2次魔法，此后每满15级再增加1次”。

后续修复（2026-09-26，当前未提交）：
- `extraCast` 与 `levelCast` 原先没有独立 `stacking` 标识，同一英雄特长来源下被奖励系统归为同一叠加组，只保留一个 `+1`。
- 现分别增加 `aegrenalExtraCast` 与 `aegrenalLevelCast`，使固定额外施法和等级成长施法可以相加。
- 预期次数为：1-14级每回合2次，15-29级3次，30-44级4次，之后每15级继续增加1次。

### 法术与二级技能

#### 四系御魔专家效果

来源提交：`7e77dfde`（2026-08-03）

涉及文件：
- [Hero3Expasion1.83/config/spells/timed.json](Hero3Expasion1.83/config/spells/timed.json)

改动记录：
- 御火、御水、御土、御气四种法术的专家级法术伤害减免从 `50%` 提高到 `90%`。
- 专家级范围保持 `X`，即群体施放。

#### 吟唱法术

来源提交：`5f3feea3`（2026-09-20）

涉及文件：
- [Hero3Expasion1.83/Mods/preserve/content/config/preserve/NewOldSpells/choir.json](Hero3Expasion1.83/Mods/preserve/content/config/preserve/NewOldSpells/choir.json)

改动记录：
- 各熟练度效果统一迁移到 `battleEffects -> core:timed`。
- 吟唱现在永久增加己方全体士气 `+1`、幸运 `+1`，并通过 `CHANGES_SPELL_COST_FOR_ALLY` 使己方英雄施法消耗固定减少 `5` 点。
- `cumulative: false`，同一效果不重复叠加。
- 各熟练度描述已同步；高级原先描述的士气/幸运 `+2/+3` 被统一为实际配置的 `+1`。

#### 魔力技能

来源提交：`659ed492`（2026-09-20）

涉及文件：
- [Hero3Expasion1.83/Mods/tidesOfWar/content/config/skills/sorcery.json](Hero3Expasion1.83/Mods/tidesOfWar/content/config/skills/sorcery.json)

改动记录：
- 初级魔力保持法术伤害 `+10%`。
- 中级魔力从 `+20%` 提高到 `+25%`。
- 高级魔力从 `+30%` 提高到 `+50%`。
- 数值与中文描述已同步。

### 引擎、AI 与开发工具

#### BattleAI 法术抑制修复

来源提交：`0ac2867b`（2026-08-26）

涉及文件：
- [Hero3Expasion1.83/AI/BattleAI.dll](Hero3Expasion1.83/AI/BattleAI.dll)
- [Hero3Expasion1.83/AI/BattleAI.dll.bak](Hero3Expasion1.83/AI/BattleAI.dll.bak)

改动记录：
- 替换 `BattleAI.dll`，用于处理 AI 在法术等级抑制条件下反复选择不可释放法术而卡住的问题。
- 同时保留替换前的 DLL 为 `BattleAI.dll.bak`。
- 仓库只保存了编译后二进制；对应 VCMI 源码位于被 `.gitignore` 排除的 `temp` 工作目录，不在本仓库提交历史内。

#### VS Code 搜索范围与技能命令文档

来源提交：`0be8ded1`（2026-08-25）、`807c7503`（2026-09-07）

涉及文件：
- [.vscode/settings.json](.vscode/settings.json)
- [vcmiskill用法.md](vcmiskill用法.md)

改动记录：
- 设置 `search.useIgnoreFiles: false`，VS Code 搜索不再自动跳过被 `.gitignore` 排除的文件。
- 文档补充 `vcmiskill firstAid 1` 示例，并说明等级参数：`1` 初级、`2` 中级、`3` 高级、`0` 删除。
- 文档补充 `!cheaters`，用于检查当前游戏是否已被标记为作弊状态。

### 作弊配置、存档与仓库维护

来源提交：`986a4991`（2026-08-25）

涉及文件：
- [.gitignore](.gitignore)
- [Hero3Expasion1.83/config/cheats.json](Hero3Expasion1.83/config/cheats.json)
- `My Games/vcmi/Saves/`

改动记录：
- 将 `/temp/` 加入 `.gitignore`，VCMI 临时源码和编译工作目录不再进入主仓库提交。
- 将 `vcmiskill` 从 `heroTargetedCheats` 移到 `localCheats`，使技能修改命令不再按英雄目标作弊命令处理。
- 清理一批旧自动存档，并补充当前测试用的快速存档、战役分关存档和修改前备份存档。

### 待验证与已知不一致

- 亚撒利雅当前实际速度加成为 `+2`，描述仍写 `+1`。
- `specialSlowPav` 和部分由生物能力改作英雄法术的配置，是否完整执行仍以实战测试为准。
- BattleAI 修复需要确认游戏实际加载的是新 `BattleAI.dll`；若后续替换整套 VCMI 文件，应避免把该 DLL 覆盖回旧版。
- 自定义 `vcmiskill` 配置是否完全避免作弊标记，需要分别验证本地命令执行和存档载入后的状态。

## 全局规则与成长系统

### 当前未提交改动：英雄技能槽与升级候选

涉及文件：
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json)
- [Hero3Expasion1.83/config/gameConfig.json](Hero3Expasion1.83/config/gameConfig.json)

当前记录：
- HotA gameBalance 覆盖中增加 `skillPerHero: 10`，英雄副技能上限从常规 8 格扩展到 10 格。
- `levelupTotalSkillsAmount` 保持 16。
- `levelupUpgradedSkillsAmount` 从 2 调整为 4，升级时已学技能可被升级的候选数量增加。
- `baseScoutingRange` 保持 7。

实现限制：
- `skillPerHero` 是全局上限，不是按英雄等级动态变化的规则。
- 仅靠 JSON 配置无法实现“20 级以后额外开放 2 个技能格”的条件逻辑；如果要做等级门槛，需要引擎侧支持或脚本化事件机制。

### 1. 英雄系统基线参考

来源日期：2026-06-07 12:29:19

涉及文件：
- [Hero3Expasion1.83/config/gameConfig.json](Hero3Expasion1.83/config/gameConfig.json)

当前 `gameConfig.json` 中 `heroes` 的基础默认值：
- `tavernInvite: false`
- `baseScoutingRange: 5`
- `specialtySecondarySkillGrowth: 5`
- `specialtyCreatureGrowth: 5`
- `levelupTotalSkillsAmount: 2`
- `levelupUpgradedSkillsAmount: 1`

说明：
- 这里保留的是引擎基线配置。实际游戏表现仍可能被已启用 mod 覆盖。

### 2. HotA balance 覆盖

来源日期：2026-06-07 12:29:19

涉及文件：
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json)

当前 HotA 的 `heroes` 覆盖值：
- `tavernInvite: true`
- `specialtyCreatureGrowth: 40`
- `specialtySecondarySkillGrowth: 10`
- `levelupTotalSkillsAmount: 8`
- `levelupUpgradedSkillsAmount: 2`
- `baseScoutingRange: 7`

说明：
- 只要 `hota.gamebalance` 子模组启用，这组覆盖值就会替代 `gameConfig.json` 中的基线值。
- 之前错误使用的字段名 `secondarySkillGrowth` 与 `creatureSpecialtyGrowth` 已修正为 schema 可识别名称。

### 8. 全局规则、难度与 spellResearch 改动

来源日期：2026-06-12

涉及文件：
- [Hero3Expasion1.83/Mods/hota/Mods/spellResearch/mod.json](Hero3Expasion1.83/Mods/hota/Mods/spellResearch/mod.json)
- [Hero3Expasion1.83/config/difficulty.json](Hero3Expasion1.83/config/difficulty.json)
- [Hero3Expasion1.83/config/gameConfig.json](Hero3Expasion1.83/config/gameConfig.json)
- [Hero3Expasion1.83/config/spells/timed.json](Hero3Expasion1.83/config/spells/timed.json)

当前 `spellResearch` 设置：
- `spellResearchCostMultiplierPerReroll: [0, 0, 0, 0, 0]`
- `spellResearchPerDay: [99, 99, 99, 99, 99]`
- `spellResearchCost` 1-3级：`1000 gold`
- `spellResearchCost` 4-5级：`1000 gold + 1 mercury + 1 sulfur + 1 crystal + 1 gems`

当前 `difficulty.json` 的 `human.king.resources`：
- `wood: 90`
- `mercury: 90`
- `ore: 90`
- `sulfur: 90`
- `crystal: 90`
- `gems: 90`
- `gold: 999990`

当前 `gameConfig.json` 相关值：
- `heroes.baseScoutingRange: 7`
- `heroes.specialtySecondarySkillGrowth: 10`
- `heroes.specialtyCreatureGrowth: 40`
- `heroes.levelupTotalSkillsAmount: 4`
- `heroes.levelupUpgradedSkillsAmount: 2`
- `towns.buildingsPerTurnCap: 5`

### 补记. `3a4ab7cf` 与 `a932a0c7` 的全局规则部分

来源日期：2026-06-17

涉及文件：
- [Hero3Expasion1.83/config/gameConfig.json](Hero3Expasion1.83/config/gameConfig.json)
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json)

本次提交改动记录：
- `config/gameConfig.json`
- `combat.abilityBias` 从 `25` 改为 `0`
- 这会关闭基于历史结果的能力触发概率平滑修正。
- 结果是战斗特技触发改回完全独立随机。

- `hota/Mods/gameBalance/mod.json`
- `heroes.levelupTotalSkillsAmount` 从 `8` 改为 `16`。

当前结论：
- 战斗中的 `abilityBias` 已被关闭。
- `levelupTotalSkillsAmount = 16` 这一项后来也在后续日志中被再次记录，这里补的是最初提交来源。

### 16. 技能数值、学习与加载链记录

来源日期：2026-06-19

涉及文件：
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/spellsPavilion/learningPyramids.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/spellsPavilion/learningPyramids.json>)
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skillHotA.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skillHotA.json)
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skills.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skills.json)
- [Hero3Expasion1.83/Mods/tidesOfWar/content/config/skills/scouting.json](Hero3Expasion1.83/Mods/tidesOfWar/content/config/skills/scouting.json)
- [Hero3Expasion1.83/config/skills.json](Hero3Expasion1.83/config/skills.json)

本次 push 已提交的改动记录：
- `learningPyramids.json`
- `core:learning` 的经验加成改为：
- `basic: 50%`
- `advanced: 100%`
- `expert: 200%`
- 源力系赠送法术链仍保留：
- `primeMissile`
- `manaFlarePyra`
- `timeStasis`
- `curseOfPharaoh`

- `skillHotA.json`
- `core:pathfinding` 的 `BASE_TILE_MOVEMENT_COST` 进一步下调。
- 当前最低地格消耗描述与数值对应为：
- `basic: 85`
- `advanced: 70`
- `expert: 65`
- 对应 `main2` 调整为：
- `-15 / -20 / -35`

- `tidesOfWar/content/config/skills/scouting.json`
- `core:necromancy` 的数值改为：
- `basic: 15`
- `advanced: 30`
- `expert: 60`
- `core:scouting` 仍保持：
- 视野 `1 / 3 / 5`
- 额外移动力 `100 / 200 / 300`

- `config/skills.json`
- 原版基线技能数值被改为：
- `pathfinding: 50 / 75 / 100`
- `archery: 15 / 30 / 60`
- `logistics: 20 / 40 / 80`

- `hotaGameBalance/skills.json`
- 文件内也同步写入了 `core:logistics = 20 / 40 / 80`。
- 但当前仓库下 `gameBalance/mod.json` 没有把这个 `skills.json` 挂进 `skills` 加载列表。
- 因此这部分内容目前仅记录“文件已改”，不单独认定为最终一定生效。

当前结论：
- 本次 push 同时改动了原版基线技能、Tides of War 技能覆盖、New Pavilion 的 learning 覆盖、以及 Fairy / Courtyard 的局部玩法配置。
- `learning / necromancy / pathfinding / logistics / archery` 相关效果，需要按加载链分别判断最终生效值。
- `hotaGameBalance/skills.json` 当前仍属于“文件存在改动，但未确认进入加载链”的状态。

## 英雄可选性与特殊英雄

### 当前未提交改动：特殊英雄放开

涉及文件：
- [Hero3Expasion1.83/config/heroes/special.json](Hero3Expasion1.83/config/heroes/special.json)
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Bast.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Bast.json>)
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Varn.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Varn.json>)
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Zamonth.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Zamonth.json>)

当前记录：
- `roland` 的 `special` 从 `true` 改为 `false`。
- `dracon` 的 `special` 从 `true` 改为 `false`。
- New Pavilion 英雄中：
- `Bast` 的 `special` 从 `true` 改为 `false`。
- `Varn` 的 `special` 从 `true` 改为 `false`。
- `Zamonth` 的 `special` 从 `true` 改为 `false`。

注意：
- `special: false` 只解决全局英雄池/普通可选性问题。
- 固定地图仍可能通过地图自身的 available heroes mask 禁用英雄；例如某些 H3M 地图即使全局放开 Dracon，也不一定能在开局选择。

## 英雄特长与英雄配置

### 当前未提交改动：Azarias / 亚撒利雅

涉及文件：
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/pavilion.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/heroes/pavilion.json>)

当前记录：
- 亚撒利雅的“沙蛇”特长不再只覆盖 `wadjet`。
- 已在 extra creatures specialty 覆盖层中扩展为所有蛇类/蛇形相关生物及升级形态。
- 原“蛇妖礼官”独立组与娜迦升级链重复，现改为 `medusa` 并启用 `includeUpgrades`，覆盖美杜莎和美杜莎女王。
- 每个目标生物获得：
- 攻击成长：`PRIMARY_SKILL primarySkill.attack`，`val: 2`，`updater: TIMES_HERO_LEVEL_DIVIDE_STACK_LEVEL`
- 防御成长：`PRIMARY_SKILL primarySkill.defence`，`val: 2`，`updater: TIMES_HERO_LEVEL_DIVIDE_STACK_LEVEL`
- 速度：`STACKS_SPEED +1`
- `includeUpgrades: true`

当前覆盖目标：
- `wadjet`
- `serpentFly`
- `naga`
- `twArcane06`
- `cthCouatl`
- `mdtCouatl`
- `seaserpent`
- `havC13`
- `hotaCouatl`

文本同步：
- 描述改为：`每对应生物等级提高所有蛇类生物及其升级形态20%的攻击力和防御力。速度+1。`

### 当前未提交改动：Zamonth / 萨蒙特

涉及文件：
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Zamonth.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Zamonth.json>)

当前记录：
- 保留木乃伊转化特长。
- 额外增加木乃伊速度特长：
- `STACKS_SPEED +4`
- 目标：`mummy`
- `includeUpgrades: true`

### 当前未提交改动：Elspeth / 埃尔斯佩思

涉及文件：
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Elspeth.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Elspeth.json>)

当前记录：
- 开场自动施法 `spell.dragonStrength` 的 `val` 从 10 调整为 50。
- 其他生命之源、火系法术掌握等配置未在本次 diff 中继续改动。

### 当前确认：干扰术特长

涉及文件：
- [Hero3Expasion1.83/Mods/hota/Mods/interference/content/config/rampart/heroes/giselle.json](Hero3Expasion1.83/Mods/hota/Mods/interference/content/config/rampart/heroes/giselle.json)
- [Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Hanester.json](Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Hanester.json)

当前记录：
- 干扰术英雄特长目前有 2 个：
- `Giselle / 吉赛尔`
- `Hanester / 哈内斯特`
- 两者特长配置一致：
- `secondary: interference`
- `PRIMARY_SKILL spellpower`
- `val: -5`
- `valueType: PERCENT_TO_TARGET_TYPE`
- `updater: TIMES_HERO_LEVEL`

区别：
- 吉赛尔初始高级干扰术。
- 哈内斯特初始初级干扰术 + 初级智力，并自带 `antiMagic`。

### 18. `havAhero05B / havAhero05special` 航海术英雄重做，`elspeth` 生命之源扩展

来源日期：2026-07-05

涉及文件：
- [Hero3Expasion1.83/Mods/haven/content/config/haven/heroes/havAhero05B.json](Hero3Expasion1.83/Mods/haven/content/config/haven/heroes/havAhero05B.json)
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Elspeth.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/heroesPavilion/Elspeth.json>)

本次更新记录：
- `havAhero05B.json`
- 统一整理 `Wesley / 艾伦` 文本与 JSON 结构，修正为干净可读版本。
- `Wesley`
- 保留原有航海术成长特长：`MOVEMENT heroMovementSea`，`updater = TIMES_HERO_LEVEL`，`val = 5`，`valueType = PERCENT_TO_TARGET_TYPE`
- `艾伦 / havAhero05special`
- 在原有航海术成长基础上新增：
- `FREE_SHIP_BOARDING`
- `SIGHT_RADIUS +5`
- `MOVEMENT heroMovementSea +5000`
- `GENERATE_RESOURCE gold +5000`
- `GENERATE_RESOURCE wood +5`
- `GENERATE_RESOURCE ore +5`
- `WHIRLPOOL_PROTECTION`
- `MANA_REGENERATION +50`
- `MANA_PERCENTAGE_REGENERATION +30`
- `SPELLS_OF_SCHOOL water`
- `MAGIC_SCHOOL_SKILL spellSchool.water = 3`
- 同步更新艾伦特长说明，明确当前实际效果为：航海术强化、上下船免费、海上高机动、资源收益、漩涡免疫、每日法力恢复、直接掌握并专家化全部水系魔法。

- `Elspeth.json`
- 保留 `health1 = STACK_HEALTH +1`
- 将 `health2` 改为成长型生命特长：
- `STACK_HEALTH`
- `updater = TIMES_HERO_LEVEL`
- `val = 4`
- `valueType = PERCENT_TO_BASE`
- 这意味着生命值百分比加成改为随英雄等级成长，而不是固定总值。
- 新增开场自动施法：
- `OPENING_BATTLE_SPELL -> spell.dragonStrength`
- 新增火系法术掌握：
- `SPELLS_OF_SCHOOL fire`
- `MAGIC_SCHOOL_SKILL spellSchool.fire = 3`
- 同步重写 `texts.specialty.description / tooltip`，使“生命之源”文本与当前配置一致。

### 17. `ft12_seliva` 幻影射手特长追加能力同步

来源日期：2026-06-19

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft12_seliva.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft12_seliva.json)

本次更新记录：
- 重新确认 `hota.factory:hotaGunmanUp` 的“无限反击”原生写法不是 `ADDITIONAL_RETALIATION 99`。
- 当前引擎/模组已支持直接使用：
- `UNLIMITED_RETALIATIONS`
- `RANGED_RETALIATION`
- `FIRST_STRIKE`

- `ft12_seliva.json`
- 明确采用“英雄特长给兵种加 bonus”的实现方式。
- 不改 `sharpshooter` 兵种本体。
- 只在 `ftL_Seliva.specialty.bonuses` 下通过 `CREATURE_TYPE_LIMITER creature=sharpshooter` 生效。
- 保留原有：
- `CREATURE_DAMAGE creatureDamageBoth +2`
- 升级来源：
- `creature.archer`
- `creature.marksman`
- `creature.woodElf`
- `creature.grandElf`
- `deathvalley:boneHook`
- `deathvalley:flayer`
- `asylum:shadowhunter`
- `asylum:phantomhunter`
- 赛丽娃的幻影射手现追加：
- `LIFE_DRAIN 100`
- `FREE_SHOOTING`
- `UNLIMITED_RETALIATIONS`
- `RANGED_RETALIATION`
- `FIRST_STRIKE`
- `ENEMY_DEFENCE_REDUCTION 100`
- `CATAPULT`
- `STACK_HEALTH +10`

- 文本已同步更新为当前实际效果：
- `description` 改为中文实装说明。
- `tooltip` 改为英文实装说明。
- “骷髅护卫 / 骷髅法师” 文案同步修正为当前实际升级对象：
- `白骨弓箭手`
- `剥皮者`

### 15. `P_renata` 死骑特长扩展

来源日期：2026-06-17

涉及文件：
- [Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json](Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json)

本次更新记录：
- `P_renata.json`
- 将文件重写为可严格通过 JSON 解析的干净版本。
- 修复原先损坏的 `texts.name`、`texts.biography`、`texts.specialty.name`、`texts.specialty.description` 乱码与引号问题。
- 保留 `SPECIAL_UPGRADE -> creature.dreadKnight`
- 保留并确认以下升级映射：
- `creature.champion -> creature.dreadKnight`
- `creature.cavalier -> creature.dreadKnight`
- `tidesofwar:ffpaladin -> creature.dreadKnight`
- `cathedral:cthPaladin -> creature.dreadKnight`
- `cathedral:cthTemplar -> creature.dreadKnight`
- `creature.blackKnight -> creature.dreadKnight`
- `tidesofwar:gNec06 -> creature.dreadKnight`
- 保留开场施法：
- `OPENING_BATTLE_SPELL -> spell.mirth`
- 保留法术绑定：
- `SPELL -> spell.mirth`
- 对 `blackKnight + includeUpgrades: true` 新增/保留以下特长 bonus：
- `CREATURE_DAMAGE creatureDamageBoth +15`
- `PRIMARY_SKILL primarySkill.attack +15`
- `PRIMARY_SKILL primarySkill.defence +15`
- `STACKS_SPEED +3`
- `FIRST_STRIKE`
- `BLOCKS_RETALIATION`
- `LIFE_DRAIN 100`
- `ATTACKS_ALL_ADJACENT`
- `JOUSTING 5`
- `DEATH_STARE deathStareGorgon 10`
- `ADDITIONAL_ATTACK 1`
- `FEROCITY 1`
- `DESTRUCTION destructionKillPercentage 25, addInfo 20`

校验记录：
- `P_renata.json` 当前已通过严格 JSON 校验。

### 13. `eovacius` 与 `P_renata` 当前配置更新记录

来源日期：2026-06-14

涉及文件：
- [Hero3Expasion1.83/Mods/hota/Mods/cove/Content/config/hota/cove/heroes/eovacius.json](Hero3Expasion1.83/Mods/hota/Mods/cove/Content/config/hota/cove/heroes/eovacius.json)
- [Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json](Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json)

当前 `eovacius` 配置记录：
- 初始技能现为 `basic wisdom`、`basic mysticism`、`basic waterMagic`
- 保留原有 `clone` 相关特长：`type: SPELL`, `subtype: spell.specialClone`
- `specialty.base` 现为 `type: SPECIAL_UPGRADE`, `addInfo: hota.factory:hotaGunmanUp`
- 当前可升级为 `hota.factory:hotaGunmanUp` 的兵种包括：
- `haven:havC05`
- `haven:havC06`
- `hota.factory:hotaGunman`
- `courtyard:arquebusier`
- `courtyard:musketeer`
- `cathedral:cthWitchHunter`
- `cathedral:cthEvilHunter`
- `creature.pirate`
- `creature.corsair`
- `creature.seadog`
- 额外加成已写入：
- `CREATURE_DAMAGE creatureDamageBoth +10`，限制到 `hota.factory:hotaGunmanUp` 及其升级
- `STACKS_SPEED +2`，限制到 `hota.factory:hotaGunman` 及其升级
- 传记文本末尾补充了技能备注：`(智慧/神秘/气/土/水/后勤/箭术/战术)`

当前 `P_renata` 配置记录：
- 初始技能现为 `basic wisdom`、`basic runes`、`basic airMagic`
- 保留初始 `spellbook` 条目 `mirth`
- `specialty.base` 维持为 `type: SPECIAL_UPGRADE`, `addInfo: creature.dreadKnight`
- 当前启用的升级映射包括：
- `creature.champion -> creature.dreadKnight`
- `creature.cavalier -> creature.dreadKnight`
- `tidesofwar:ffpaladin -> creature.dreadKnight`
- `cathedral:cthPaladin -> creature.dreadKnight`
- `cathedral:cthTemplar -> creature.dreadKnight`
- 开场战斗施法仍为：
- `type: OPENING_BATTLE_SPELL`
- `subtype: spell.mirth`
- `val: 10`
- 法术绑定仍为：
- `type: SPELL`
- `subtype: spell.mirth`
- 黑骑士系加成维持：
- `CREATURE_DAMAGE creatureDamageBoth +15`
- `PRIMARY_SKILL primarySkill.attack +15`
- `PRIMARY_SKILL primarySkill.defence +15`
- `STACKS_SPEED +2`

校验记录：
- `eovacius.json` 当前已通过 JSON 语法校验。
- `P_renata.json` 当前已通过 JSON 语法校验。

### 12. Courtyard `14Ekaterina` 祈祷特长与开场施法确认

来源日期：2026-06-14

涉及文件：
- [Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Ekaterina.json](Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/heroes/Ekaterina.json)
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/spellsNew.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/spellsNew.json>)

当前 `14Ekaterina` 配置确认如下：
- 初始技能为 `basic wisdom` 与 `basic logistics`
- 初始 `spellbook` 包含 `pacifism` 与 `prayer`
- `specialty.bonuses` 同时保留以下四项：
- `pacifism`：`type: SPELL`, `subtype: spell.pacifism`
- `prayer`：`type: SPECIAL_PECULIAR_ENCHANT`, `subtype: spell.prayer`
- `choir`：`type: OPENING_BATTLE_SPELL`, `subtype: spell.prayer`, `val: 10`
- `bind`：`type: SPELL`, `subtype: spell.prayer`, `val: 1`

本次确认结论：
- `Ekaterina` 现在已经可以在战斗开场自动释放 `prayer`。
- 该 `prayer` 会按当前工程里与 `Loynis` 相同的 prayer-specialty 规则生效。
- 不需要在 `spellHero.json` 再额外添加 `courtyard:14Ekaterina` 的 `specialty#override`。
- 之前尝试添加 hero-level `specialty#override` 会覆盖原有 `specialty.bonuses`，反而导致 `choir` / `bind` / `pacifism` / `SPECIAL_PECULIAR_ENCHANT` 被冲掉。

### 11. Fairy / Preserve 英雄配置后续记录

来源日期：2026-06-13

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json)
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft2_meri.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft2_meri.json)
- [Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json](Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json)
- [Hero3Expasion1.83/Mods/preserve/mod.json](Hero3Expasion1.83/Mods/preserve/mod.json)

本次 push 已提交的改动记录：
- `ft16_arina.json`：初始 `wisdom` 从 `basic` 改为 `expert`
- `ft2_meri.json`：新增初始 `spellbook` 条目 `townPortal` 与 `dimensionDoor`
- `preserve/mod.json`：新增依赖列表 `["tidesOfWar", "cathedral"]`
- `P_renata.json`：启用了额外的 `SPECIAL_UPGRADE` 映射：
- `tidesofwar:ffpaladin -> creature.dreadKnight`
- `cathedral:cthPaladin -> creature.dreadKnight`
- `cathedral:cthTemplar -> creature.dreadKnight`

### 10. Asylum `K_viola` 深渊号角法术接入

来源日期：2026-06-13

涉及文件：
- [Hero3Expasion1.83/Mods/asylum/content/config/asylum/heroes/K_viola.json](Hero3Expasion1.83/Mods/asylum/content/config/asylum/heroes/K_viola.json)
- [Hero3Expasion1.83/Mods/asylum/mod.json](Hero3Expasion1.83/Mods/asylum/mod.json)
- [Hero3Expasion1.83/Mods/asylum/content/config/asylum/NewOldSpells/hornSpell.json](Hero3Expasion1.83/Mods/asylum/content/config/asylum/NewOldSpells/hornSpell.json)

当前 `k_viola` 配置记录：
- 保留原有 `hypnotize` 特长成长：
- `SPECIAL_SPELL_LEV`
- `subtype: spell.hypnotize`
- `updater: TIMES_HERO_LEVEL`
- `val: 5`
- 初始 `spellbook` 现包含：
- `hypnotize`
- `asylum:hornSpell`
- 初始 `wisdom` 改为 `expert`

### 9. Preserve `P_renata` 特长重写

来源日期：2026-06-12 03:15:00

涉及文件：
- [Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json](Hero3Expasion1.83/Mods/preserve/content/config/preserve/heroes/P_renata.json)

当前 `p_renata` 特长配置：
- 保留初始 `spellbook` 条目 `mirth`
- `base.type: SPECIAL_UPGRADE`
- `base.addInfo: creature.dreadKnight`
- 当前启用的升级映射：
- `creature.champion -> creature.dreadKnight`
- `creature.cavalier -> creature.dreadKnight`
- 额外规划的 `ffpaladin`、`cthPaladin`、`cthTemplar` 映射已写入但仍处于注释状态。
- 开场战斗施法：
- `type: OPENING_BATTLE_SPELL`
- `subtype: spell.mirth`
- `val: 10`
- 保留法术绑定：
- `type: SPELL`
- `subtype: spell.mirth`
- 黑骑士系特长加成修正为 `includeUpgrades: true`：
- `CREATURE_DAMAGE creatureDamageBoth +15`
- `PRIMARY_SKILL primarySkill.attack +15`
- `PRIMARY_SKILL primarySkill.defence +15`
- `STACKS_SPEED +2`

当前特长文本意图：
- 战斗开场自动释放 `mirth`
- 隐藏效果给予 `dreadKnight` 战斗加成
- 隐藏效果同时允许选定的骑士系兵种升级为 `dreadKnight`

### 8. Fairy 英雄配置部分

来源日期：2026-06-12

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft12_seliva.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft12_seliva.json)
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json)

当前 `Seliva` 特长配置：
- 保留原有效果：所带兵种最小与最大伤害都获得 `+2`
- 通过 `SPECIAL_UPGRADE` 新增类似 Gelu 的隐藏升级效果。
- 升级映射为：`creature.archer`、`creature.marksman`、`creature.woodElf`、`creature.grandElf` 全部可升级为 `creature.sharpshooter`
- 特长文本已补充该隐藏的神射手升级效果。

当前 `Arina` 初始技能：
- `basic diplomacy`
- `basic wisdom`
- `basic logistics`

### 6. Elrisa 初始 spellbook 清理

来源日期：2026-06-07 14:32:00

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft15_elrisa.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft15_elrisa.json)

当前 `Elrisa` 特长文本与 spellbook 设置：
- 特长描述更新为 `初始即掌握所有1-3级魔法`
- `tooltip` 更新为 `All 1-3 level spells in spellbook.`
- 初始 `spellbook` 已清理为唯一且去重后的 1-3 级法术列表。

当前 `spellbook` 已确认包含以下 spell id：
- `magicArrow`
- `haste`
- `curse`
- `manaFlarePyra`
- `primeMissile`
- `precision`
- `bloodlust`
- `protectFire`
- `slow`
- `disruptingRay`
- `lightningBolt`
- `luck`
- `shield`
- `stoneSkin`
- `cure`
- `protectAir`
- `fireWall`
- `blind`
- `dispel`
- `bless`
- `protectWater`
- `mdtCancel`
- `waspSwarm`
- `quicksand`
- `deathRipple`
- `iceBolt`
- `removeObstacle`
- `fireball`
- `landMine`
- `quickStrikes`
- `weakness`
- `timeStasis`
- `airShield`
- `sacrifice`
- `counterstrike`
- `earthquake`
- `hypnotize`
- `levitation`
- `mdtDivineArrows`
- `mdtBind`
- `animateDead`
- `antiMagic`
- `destroyUndead`
- `misfortune`
- `mdtAuraOfPower`
- `reconstruction`
- `protectEarth`
- `enchantedWeapon`
- `frostRing`
- `mirth`
- `regeneration`
- `confusion`
- `forgetfulness`
- `teleport`
- `curseOfPharaoh`

### 5. Scholar 技能与 Arina 外交特长调整

来源日期：2026-06-07 14:05:00

涉及文件：
- [Hero3Expasion1.83/config/skills.json](Hero3Expasion1.83/config/skills.json)
- [Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json](Hero3Expasion1.83/Mods/Fairy/content/config/fairy/heroes/ft16_arina.json)

当前 `scholar` 配置：
- `basic: LEARN_MEETING_SPELL_LIMIT = 3`
- `advanced: LEARN_MEETING_SPELL_LIMIT = 4`
- `expert: LEARN_MEETING_SPELL_LIMIT = 5`

当前 `Arina` 外交特长配置：
- 基础特长仍为 `secondary: diplomacy`
- 新增自定义 bonus：`WANDERING_CREATURES_JOIN_BONUS +3`
- 描述已按实际机制更新：
- 每级降低投降费用 `5%`
- 使中立生物敌意值降低 `3`
- `tooltip` 也已同步写入投降折扣与中立生物敌意降低效果。

## 魔法、法术研究与战斗效果

### 当前未提交改动：Sacrifice / 牺牲

涉及文件：
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/sacrificeSelfkill.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/sacrificeSelfkill.json>)

当前记录：
- 保留现有技能效果：
- `type: core:damage`
- `killByPercentage: true`
- 恢复原始牺牲魔法表现：
- 动画：`C01SPE0`
- 透明度：`0.5`
- 音效：`SACRIF1`
- 清理 `targetCondition` 中的 JSON 注释，使文件保持标准 JSON 可解析。

### 16. 法术与技能相关部分

来源日期：2026-06-19

涉及文件：
- [Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/spells/quagmire.json](Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/spells/quagmire.json)
- [Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/spellsPavilion/learningPyramids.json](<Hero3Expasion1.83/Mods/New Pavilion/Mods/New Pavillion/Content/spellsPavilion/learningPyramids.json>)

本次 push 已提交的改动记录：
- `quagmire.json`
- `禁足 / quagmire` 的实际持续回合数改为：
- `basic: 3`
- `advanced: 6`
- `expert: 12`
- 当前描述文本仍写作 `1 / 2 / 3 回合`
- 也就是说当前该法术存在“文本未同步到实际数值”的状态。

- `learningPyramids.json`
- `core:learning` 的经验加成改为：
- `basic: 50%`
- `advanced: 100%`
- `expert: 200%`
- 源力系赠送法术链仍保留：
- `primeMissile`
- `manaFlarePyra`
- `timeStasis`
- `curseOfPharaoh`

### 14. 牺牲改版、召唤额度与 HotA 升级候选

来源日期：2026-06-15

涉及文件：
- [Hero3Expasion1.83/Mods/asylum/content/config/asylum/creatures/shadowmare.json](Hero3Expasion1.83/Mods/asylum/content/config/asylum/creatures/shadowmare.json)
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/sacrificeSelfkill.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/sacrificeSelfkill.json>)
- [Hero3Expasion1.83/Mods/extra creatures specialty/mod.json](<Hero3Expasion1.83/Mods/extra creatures specialty/mod.json>)
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json)
- [Hero3Expasion1.83/config/creatures/inferno.json](Hero3Expasion1.83/config/creatures/inferno.json)

本次 push 已提交的改动记录：
- `shadowmare.json`
- 阴影兽的 `SPECIFIC_SPELL_POWER` 对 `spell.summonApps` 的值从 `40` 改为 `4000000`。
- 这会极大抬高阴影兽对“驱役幽影”的可用生命额度上限。

- `inferno.json`
- 邪神王的 `SPECIFIC_SPELL_POWER` 对 `spell.summonDemons` 的值从 `50` 改为 `5000000`。
- 这会极大抬高邪神王对“召唤恶鬼”的可用生命额度上限。

- `sacrificeSelfkill.json`
- 新增 `core:sacrifice` 覆写文件。
- 将原版 `牺牲 / core:sacrifice` 改为直接伤害法术。
- 动画与音效改为霹雳闪电风格：`C03SPA0` / `C11SPA1` + `LIGHTBLT`
- `battleEffects.sacrifice.type` 改为 `core:damage`
- 启用 `killByPercentage: true`
- 四档法术等级统一设为 `cost: 0`
- 四档法术等级统一设为 `power: 10000`
- `flags` 调整为负面伤害法术：`positive: false`, `rising: false`, `damage: true`, `negative: true`

- `extra creatures specialty/mod.json`
- 在 `spells` 列表中新增 `config/spells/sacrificeSelfkill.json`
- 让 `extra creatures specialty` 启用时自动加载牺牲覆写。
- 顺手去掉了 `heroes` 列表末尾的多余尾逗号。

- `gameBalance/mod.json`
- `heroes.levelupTotalSkillsAmount` 从 `4` 改为 `16`
- 当前 HotA balance 的升级可选技能总槽位恢复为 `16`。

当前结论：
- `牺牲` 的改版已转为并入 `extra creatures specialty` 加载，不再依赖单独测试 mod。
- 阴影兽与邪神王这两类“吃尸体转生物”的能力都被改成了极高生命额度版本。
- 实际召唤数量仍然会继续受目标尸体总生命值限制。

### 补记. 士气/幸运类 timed spell 数值

来源日期：2026-06-17

涉及文件：
- [Hero3Expasion1.83/config/spells/timed.json](Hero3Expasion1.83/config/spells/timed.json)

本次提交改动记录：
- `mirth` 调整为：
- `base: +2 morale`
- `advanced: +4 morale`
- `expert: +8 morale`
- `sorrow` 调整为：
- `base: -2 morale`
- `advanced: -4 morale`
- `expert: -8 morale`
- `fortune` 调整为：
- `base: +2 luck`
- `advanced: +4 luck`
- `expert: +8 luck`
- `misfortune` 调整为：
- `base: -2 luck`
- `advanced: -4 luck`
- `expert: -8 luck`

当前结论：
- 四个士气/幸运类 timed spell 当前都被改成了远高于原版的数值版本。

### 12. Prayer 特长实际数值来源

来源日期：2026-06-14

涉及文件：
- [Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/spellsNew.json](<Hero3Expasion1.83/Mods/extra creatures specialty/content/config/spells/spellsNew.json>)

当前 prayer-specialty 的实际数值来源：
- 来源不是单独的 hero override，而是 `extra creatures specialty` 对 `core:prayer` 的 spell-level patch。
- `spellsNew.json` 中 `core:prayer` 已按兵种等级分段写入固定加成。
- 对应判定依赖 `HAS_ANOTHER_BONUS_LIMITER` + `SPECIFIC_SPELL_DAMAGE` + `spell.prayer`。

当前 prayer-specialty 分段效果记录：
- `none/basic`
- `1-5级`：`attack/defence/speed +5`
- `6级`：`attack/defence/speed +4`
- `7级`：`attack/defence/speed +3`
- `advanced/expert`
- `1-5级`：`attack/defence/speed +7`
- `6级`：`attack/defence/speed +6`
- `7级`：`attack/defence/speed +5`

### 11. Timed spell 风险记录

来源日期：2026-06-13

涉及文件：
- [Hero3Expasion1.83/config/spells/timed.json](Hero3Expasion1.83/config/spells/timed.json)

本次 push 中 `timed.json` 的记录如下：
- `slayer.expert.range` 已从小写 `x` 修正为大写 `X`
- `antiMagic.expert.range` 当前仍为小写 `x`
- `magicMirror` 当前把 `expert` 写在了 `levels.base` 内部，而不是同级 level block

风险说明：
- `slayer` 这项修正与常规法术范围写法一致。
- `antiMagic.expert.range: "x"` 如果引擎严格要求大写 `X`，则这里可能无效。
- `magicMirror.levels` 当前结构看起来不合法，是较可能的法术配置问题来源。
- 本条主要记录当时 push 的已提交状态，不代表已完成正确性验证。

### 10. Asylum 本地 `hornSpell` 法术配置

来源日期：2026-06-13

涉及文件：
- [Hero3Expasion1.83/Mods/asylum/content/config/asylum/NewOldSpells/hornSpell.json](Hero3Expasion1.83/Mods/asylum/content/config/asylum/NewOldSpells/hornSpell.json)

当前本地 `asylum:hornSpell` 配置：
- 将 HotA 的宝物附带法术改造成 `asylum` 本地普通战斗法术。
- `type: combat`
- `targetType: CREATURE`
- `school: water`
- `level: 5`
- `levels.base.cost: 20`
- `levels.base.power: 40`
- `range: 0`
- 使用 `core:demonSummon`
- 召唤单位为 `hota.neutralcreatures:fangarm`
- `permanent: true`
- 目标限制排除了 `NON_LIVING`、`SIEGE_WEAPON`、`UNDEAD`、`GARGOYLE`、`MECHANICAL`

### 8. Slayer expert 范围记录

来源日期：2026-06-12

涉及文件：
- [Hero3Expasion1.83/config/spells/timed.json](Hero3Expasion1.83/config/spells/timed.json)

当前 `slayer` 的 expert 设置：
- 在 `expert` 下新增了 `range: "x"`
- 这里记录的是当时 push 的实际提交值，不代表该写法已经过正确性验证。

### 7. Fairy 依赖、spellResearch 与 `disruptingRay` 更新

来源日期：2026-06-09 22:42:21

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/mod.json](Hero3Expasion1.83/Mods/Fairy/mod.json)
- [Hero3Expasion1.83/Mods/hota/Mods/spellResearch/mod.json](Hero3Expasion1.83/Mods/hota/Mods/spellResearch/mod.json)
- [Hero3Expasion1.83/config/spells/timed.json](Hero3Expasion1.83/config/spells/timed.json)

当前 `HotA spellResearch` 覆盖：
- `spellResearch: true`
- `spellResearchCostMultiplierPerReroll: [0, 0, 0, 0, 0]`
- `spellResearchPerDay: [10, 10, 10, 10, 10]`
- `spellResearchCost` 改为：
- 1级：`1000 gold + 1 mercury + 1 sulfur + 1 crystal + 1 gems`
- 2级：`1000 gold + 1 mercury + 1 sulfur + 1 crystal + 1 gems`
- 3级：`1000 gold + 1 mercury + 1 sulfur + 1 crystal + 1 gems`
- 4级：`1000 gold + 1 mercury + 2 sulfur + 1 crystal + 2 gems`
- 5级：`1000 gold + 2 mercury + 2 sulfur + 2 crystal + 2 gems`

当前 `disruptingRay` 的 expert 级行为：
- 在 `expert` 下新增 `range: "X"`
- 结果是 `毁灭之光 / disruptingRay` 在 expert 时变为群体目标。
- `base` 与 `advanced` 仍保持单体，且持续累积永久减防。

### 4. `summonGhost` / 召唤恶灵 法术改动

来源日期：2026-06-07 12:29:19

涉及文件：
- [Hero3Expasion1.83/Mods/tidesOfWar/content/config/spells/summonGhost/summonGhost.json](Hero3Expasion1.83/Mods/tidesOfWar/content/config/spells/summonGhost/summonGhost.json)

当前 `summonGhost` / `召唤恶灵` 法术配置：
- 法术等级：`5`
- 基础威力：`10`
- 基础出现概率：`2`
- 阵营出现概率：
- `necropolis: 12`
- `dungeon: 6`
- `inferno: 6`
- 魔法学派标记：
- `earth: true`
- `air/fire/water: false`
- 不同 mastery 的法力消耗：
- `none: 25`
- `base: 20`
- 召唤单位 id：`tidesofwar:mdtGhost`
- 召唤类型：
- `exclusive: false`
- `permanent: true`
- 不同 mastery 的威力倍率：
- `none: 1`
- `basic: 2`
- `advanced: 3`
- `expert: 4`

描述文本：
- `"{召唤恶灵}\r\n\r\n召唤恶灵参战`

## 模组依赖、加载链与配置清理

### 16. 复合 push 的加载链结论

来源日期：2026-06-19

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/mod.json](Hero3Expasion1.83/Mods/Fairy/mod.json)
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skills.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/content/config/hotaGameBalance/skills.json)
- [Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json](Hero3Expasion1.83/Mods/hota/Mods/gameBalance/mod.json)

本次 push 已提交的改动记录：
- `Fairy/mod.json`
- 新增依赖：
- `asylum`
- `deathvalley`

当前结论：
- 本次 push 同时改动了原版基线技能、Tides of War 技能覆盖、New Pavilion 的 learning 覆盖、以及 Fairy / Courtyard 的局部玩法配置。
- `hotaGameBalance/skills.json` 当前仍属于“文件存在改动，但未确认进入加载链”的状态。

### 15. `preserve` 依赖确认与 JSON 清理

来源日期：2026-06-17

涉及文件：
- [Hero3Expasion1.83/Mods/preserve/mod.json](Hero3Expasion1.83/Mods/preserve/mod.json)

本次更新记录：
- `preserve/mod.json`
- 重写为可严格通过 JSON 解析的干净版本。
- 修复 `depends` 后缺失逗号导致的结构错误。
- 将 `chinese.name` 与 `chinese.description` 修正为正常 UTF-8 中文。
- 当前依赖确认如下：
- 保留 `tidesOfWar`
- 保留 `cathedral`
- 保留 `hota.bulwark`
- 不需要新增 `New Pavilion`

校验记录：
- `preserve/mod.json` 当前已通过严格 JSON 校验。

### 补记. Courtyard 依赖与职业技能

来源日期：2026-06-17

涉及文件：
- [Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/classes/magicHero.json](Hero3Expasion1.83/Mods/Courtyard/Content/config/courtyard/classes/magicHero.json)
- [Hero3Expasion1.83/Mods/Courtyard/mod.json](Hero3Expasion1.83/Mods/Courtyard/mod.json)

本次提交改动记录：
- `Courtyard/classes/magicHero.json`
- `philosopher` 职业的 `secondarySkills` 新增：
- `"runes" : 4`

- `Courtyard/mod.json`
- 新增依赖：
- `hota.bulwark`

当前结论：
- `philosopher` 现在已允许出现 `runes`。
- `Courtyard` 现在显式依赖 `hota.bulwark`。

### 11. Preserve 依赖新增

来源日期：2026-06-13

涉及文件：
- [Hero3Expasion1.83/Mods/preserve/mod.json](Hero3Expasion1.83/Mods/preserve/mod.json)

本次 push 已提交的改动记录：
- `preserve/mod.json`：新增依赖列表 `["tidesOfWar", "cathedral"]`

### 10. Asylum 模组依赖与法术注册

来源日期：2026-06-13

涉及文件：
- [Hero3Expasion1.83/Mods/asylum/mod.json](Hero3Expasion1.83/Mods/asylum/mod.json)
- [Hero3Expasion1.83/Mods/asylum/content/config/asylum/NewOldSpells/hornSpell.json](Hero3Expasion1.83/Mods/asylum/content/config/asylum/NewOldSpells/hornSpell.json)

当前 `asylum` 模组依赖与法术注册：
- 新增依赖：`hota.neutralCreatures`
- 新增本地法术注册：
- `config/asylum/NewOldSpells/hornSpell.json`

### 7. Fairy 模组依赖列表

来源日期：2026-06-09 22:42:21

涉及文件：
- [Hero3Expasion1.83/Mods/Fairy/mod.json](Hero3Expasion1.83/Mods/Fairy/mod.json)

当前 `Fairy` 模组依赖列表：
- `hota.highlandsterrain`
- `hota.factory`
- `courtyard`
- `newoldspells+`
- `tidesofwar`
- `new pavilion.new pavillion`

## 生物、宝物与召唤能力

### 14. 阴影兽与邪神王召唤额度

来源日期：2026-06-15

涉及文件：
- [Hero3Expasion1.83/Mods/asylum/content/config/asylum/creatures/shadowmare.json](Hero3Expasion1.83/Mods/asylum/content/config/asylum/creatures/shadowmare.json)
- [Hero3Expasion1.83/config/creatures/inferno.json](Hero3Expasion1.83/config/creatures/inferno.json)

本次 push 已提交的改动记录：
- `shadowmare.json`
- 阴影兽的 `SPECIFIC_SPELL_POWER` 对 `spell.summonApps` 的值从 `40` 改为 `4000000`。
- 这会极大抬高阴影兽对“驱役幽影”的可用生命额度上限。

- `inferno.json`
- 邪神王的 `SPECIFIC_SPELL_POWER` 对 `spell.summonDemons` 的值从 `50` 改为 `5000000`。
- 这会极大抬高邪神王对“召唤恶鬼”的可用生命额度上限。

当前结论：
- 阴影兽与邪神王这两类“吃尸体转生物”的能力都被改成了极高生命额度版本。
- 实际召唤数量仍然会继续受目标尸体总生命值限制。

### 3. 招魂相关宝物改动

来源日期：2026-06-07 12:29:19

涉及文件：
- [Hero3Expasion1.83/config/artifacts.json](Hero3Expasion1.83/config/artifacts.json)

当前已记录的招魂相关宝物配置：
- `amuletOfTheUndertaker`: `UNDEAD_RAISE_PERCENTAGE +5`
- `vampiresCowl`: `UNDEAD_RAISE_PERCENTAGE +10`
- `deadMansBoots`: `UNDEAD_RAISE_PERCENTAGE +15`

组合宝物：
- [cloakOfTheUndeadKing](Hero3Expasion1.83/config/artifacts.json)

当前 `cloakOfTheUndeadKing` 的招魂升级链：
- `skeleton -> creature.skeleton`
- `walkingDead -> creature.wight`
- `wight -> creature.lich`
- `lich -> creature.dreadKnight`

组合部件：
- `amuletOfTheUndertaker`
- `vampiresCowl`
- `deadMansBoots`

## 战役与地图

### 当前确认：沙堡战役第 4 关

涉及文件：
- `Hero3Expasion1.83/Mods/new-menu/Content/Maps/Expansion/campaign-5 - Copy.vcmp`
- `Hero3Expasion1.83/Mods/new-menu/Content/Maps/Expansion/campaign-5 - Copy.vcmp/c504.vmap`

当前记录：
- 沙堡战役第 4 关 `c504.vmap` 中：
- “怨影亚伯拉罕”是地图实例显示名。
- 实际英雄类型继承 `new pavilion.new pavillion:ibrahim`。
- 监狱中的英雄是 `new pavilion.new pavillion:varn`，不是怨影亚伯拉罕。

## 待验证与提交前检查

### 当前未提交改动检查

- 验证已改 JSON 文件可解析：
- `pavilion.json`
- `Zamonth.json`
- `sacrificeSelfkill.json`
- `gameBalance/mod.json`
- `special.json` 使用 VCMI 配置格式确认；该文件含 `//` 注释，不能用标准 JSON 解析器直接校验。
- 进游戏检查：
- 亚撒利雅是否对所有目标蛇类生物生效。
- 萨蒙特手下木乃伊速度是否 +4。
- 牺牲魔法动画/音效是否恢复为原版表现。
- `skillPerHero: 10` 是否实际放开到 10 个副技能格。

### 历史待验证事项

- `禁足 / quagmire` 当前实际持续回合数为 `3 / 6 / 12`，但描述文本仍写作 `1 / 2 / 3 回合`。
  2027-01-01 复核：四档说明已按1／3／6／12回合更正，删除未经证实的击杀解除说法。仅修订文字，机制不变。
- `hotaGameBalance/skills.json` 文件存在 `core:logistics = 20 / 40 / 80`，但未确认进入 `gameBalance/mod.json` 加载链。
- `antiMagic.expert.range: "x"` 如果引擎严格要求大写 `X`，则这里可能无效。
- `magicMirror` 当前把 `expert` 写在了 `levels.base` 内部，而不是同级 level block，是较可能的法术配置问题来源。
- `slayer.expert.range` 在不同历史记录中出现过小写 `x` 与大写 `X`；最终状态需要以当前文件为准。
