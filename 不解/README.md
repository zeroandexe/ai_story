# 小说工厂 - 小说创作 Skill 套件

一套模块化、可迭代的小说创作辅助技能，覆盖从灵感构思到全书审读的完整创作流程。

> ⚠️ **重要：所有创作指令必须以「小说工厂」开头**，例如"小说工厂，写大纲"。未带关键字时，AI 不会激活 skill 系统，仅按普通方式处理请求。

---

## 套件概览

```
┌─────────────────────────────────────────────────────────────┐
│                    novel-master (协调层)                     │
│         状态管理 · 意图路由 · 阶段过渡                       │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
  ┌──────────┐        ┌──────────┐        ┌──────────┐        ┌──────────┐
  │ 构思阶段  │        │ 设计阶段  │        │ 正文写作  │        │ 审核精修  │
  │ novel-   │        │ novel-   │        │ novel-   │        │ novel-   │
  │ concept  │───────▶│ design   │───────▶│ chapter- │───────▶│ chapter- │
  └──────────┘        └──────────┘        │ write    │        │ write    │
                                          └──────────┘        │ review   │
                                                              └──────────┘
                             │                                │
                             ▼                                ▼
                      ┌──────────┐                    ┌──────────┐
                      │ 角色专门  │                    │ 审核阶段  │
                      │ novel-   │                    │ novel-   │
                      │ character│                    │ review   │
                      └──────────┘                    └──────────┘
                                                   │
                              ┌────────────────────┘
                              ▼
                       ┌──────────┐
                       │ 章节审核  │
                       │ novel-   │
                       │ chapter- │
                       │ review   │
                       └──────────┘
                              │
                              ▼
                       ┌──────────┐
                       │ 全书审读  │
                       │ novel-   │
                       │ complete-│
                       │ review   │
                       └──────────┘
                              │
                              ▼
                       ┌──────────┐
                       │ 事实指纹  │
                       │ novel-   │
                       │ fingerprint│
                       └──────────┘
                              │
                              ▼
                       ┌──────────┐
                       │ 角色记忆  │
                       │ novel-   │
                       │ character│
                       │ memory   │
                       └──────────┘
```

## 10 个 Skill 的职责

| Skill | 核心职责 | 产出文件 |
|-------|---------|---------|
| **[novel-master](novel-master/SKILL.md)** | 项目协调、状态看板、阶段路由、文件变更检测 | `project-status.md` |
| **[novel-concept](novel-concept/SKILL.md)** | 故事构思、DNA检测问卷、灵感收敛 | `00-concept-report.md` |
| **[novel-design](novel-design/SKILL.md)** | 世界观、角色、情节、大纲的系统性设计；**支持元数据变更后的世界观完全重写**；**支持 `03-events.md` 内部段落同步（根据事件链自动重写对话预设计、场景预演和逻辑检查）** | `00-meta.md` ~ `04b-threads.md` |
| **[novel-character](novel-character/SKILL.md)** | 角色创建、迭代、诊断、关系网、**声音指纹设计** | `02-characters.md` |
| **[novel-chapter-rehearsals](novel-chapter-rehearsals/SKILL.md)** | **角色互动推演** | `chapter-rehearsals/ch-xxx/script-origin.md`, `chapter-rehearsals/ch-xxx/script-working.md` |
| **[novel-chapter-write](novel-chapter-write/SKILL.md)** | 正文章节的生成与迭代精修，内建全部质量约束（感知优先、伪装结构、动作四问、情感剂量），支持基于审核报告的定向修复 | `chapters-story/ch-XXX.md` |
| **[novel-review](novel-review/SKILL.md)** | 设计文件的逻辑自洽与结构质量审核 | `05-review.md` |
| **[novel-chapter-write-review](novel-chapter-write-review/SKILL.md)** | 单章正文的单 Pass 写作质量审核 | `chapter-reviews/ch-XXX-review.md` |
| **[novel-complete-review](novel-complete-review/SKILL.md)** | 全书/分卷/中期里程碑的宏观审读与闭环检查 | `06-complete-review.md` |
| **[novel-fingerprint](novel-fingerprint/SKILL.md)** | 章节事实快照、跨章一致性对比、实体状态追踪 | `chapters-fingerprints/ch-XXX.fp` |
| **[novel-character-memory](novel-character-memory/SKILL.md)** | 按章节提取角色视角认知（自我认知、已知线索、已知事件、决定计划、态度转变），维护角色记忆库 | `character-memory/{角色名}.md` |


## 文件创建口令速查

所有口令必须以 **「小说工厂」** 开头。下表列出每个文件的创建/更新指令：

| 目标文件 | 口令示例 | 负责 Skill |
|---------|---------|-----------|
| `project-status.md` | "小说工厂，现在到哪了" / "小说工厂，项目状态" / "小说工厂，下一步" | **novel-master** |
| `00-concept-report.md` | "小说工厂，构思故事" / "小说工厂，想个创意" | **novel-concept** |
| `00-meta.md` | "小说工厂，确定元数据" / "小说工厂，设定项目定位" | **novel-design** (阶段 0) |
| `01-world.md` | "小说工厂，设计世界观" / "小说工厂，设定背景" / "小说工厂，重新设计世界观" | **novel-design** (阶段 1) |
| `02-characters.md` | "小说工厂，设计角色" / "小说工厂，人物设定" / "小说工厂，主角性格" | **novel-character** / **novel-design** (阶段 2) |
| `03-events.md` | "小说工厂，设计情节" / "小说工厂，情节安排" / "小说工厂，重点事件链" | **novel-design** (阶段 3) |
| `04-outline.md` | "小说工厂，写大纲" / "小说工厂，分章节" / "小说工厂，章节规划" | **novel-design** (阶段 4/5) |
| `04b-threads.md` | "小说工厂，设计线索" / "小说工厂，规划伏笔" | **novel-design** (阶段 5b，可选) |
| `chapter-reviews/ch-XXX-review.md` | "小说工厂，审核第X章的设定/逻辑/互动/文学" / "小说工厂，复验第X章" | **novel-chapter-write-review** |
| `chapters-story/ch-XXX.md`（生成/精修/按审核意见修复） | "小说工厂，写第X章" / "小说工厂，精修第X章" / "小说工厂，对第X章进行润色" / "小说工厂，按审核意见修复第X章" | **novel-chapter-write** |
| `05-review.md` | "小说工厂，审核设计" | **novel-review** |
| `06-complete-review.md` | "小说工厂，全书审读" / "小说工厂，整体看看" / "小说工厂，中期检查" | **novel-complete-review** |
| `00-meta.md` ~ `04-outline.md`（按审核报告修复） | "小说工厂，根据审核报告修复设计" / "小说工厂，修复设定矛盾" / "小说工厂，修复大纲问题" | **novel-design** |
| `chapters-fingerprints/ch-XXX.fp` | "小说工厂，生成第X章指纹" / "小说工厂，分析指纹" / "小说工厂，对比两章一致性" | **novel-fingerprint** |
| `character-memory/{角色名}.md` | "小说工厂，更新第X章记忆" / "小说工厂，同步ch-XXX记忆" / "小说工厂，提取角色视角" | **novel-character-memory** |
| `92-preferences.md` | "小说工厂，记录偏好" / "小说工厂，学习我的风格" | **novel-chapter-write** (可选) |
| `archive/` | 重构时自动迁移（无需口令） | **novel-design** |

> 💡 **通用规则**：如果你不确定用哪个，说"**小说工厂**，现在到哪了"，**novel-master** 会扫描项目状态并推荐下一步。

## 文件体系

创作过程中会生成以下文件：

```
project-status.md      # 项目全局状态看板（novel-master 维护）
00-concept-report.md   # 故事种子报告（novel-concept）
00-meta.md             # 项目元数据（novel-design）
00-idea.md             # 灵感碎片/素材积累（用户维护，可选）
01-world.md            # 世界观设定（novel-design）
02-characters.md       # 角色设定（novel-character / novel-design）
03-events.md           # 重点事件链（novel-design）
04-outline.md          # 章节细纲（novel-design）
04b-threads.md         # 线索追踪表（novel-design，可选）
05-review.md           # 设计审核报告（novel-review）
06-complete-review.md  # 全书审读报告（novel-complete-review）
chapters-story/
  ch-001.md            # 章节正文（novel-chapter-write 生成与精修）
  ch-002.md
chapters-fingerprints/
  ch-001.fp            # 章节事实指纹（novel-fingerprint）
  ch-002.fp
chapter-reviews/
  ch-001-review.md     # 章节审核记录（novel-chapter-write-review，可选）
character-memory/
  陈默.md              # 角色视角记忆库（novel-character-memory，可选）
  苏晓棠.md
archive/               # 废弃版本备份（重构时自动迁移）
92-preferences.md      # 用户偏好学习（novel-chapter-write，可选）
99-materials.md        # 素材库（用户维护，可选）
```

## 使用路径

### 路径 A：从零开始（推荐）
```
novel-master 启动 → novel-concept 构思 → novel-design 设计 → novel-chapter-write 正文写作 → novel-chapter-write-review 章节审核 → novel-complete-review 全书审读
```

### 路径 B：已有想法，直接设计
```
novel-master 启动 → novel-design 阶段 0~5 → novel-chapter-write 正文写作 → novel-chapter-write-review 章节审核
```

### 路径 C：元数据变更，世界重构
```
用户手动修改 00-meta.md → novel-master 检测变更 → novel-design 重新生成世界观（阶段 1 重写子流程）→ 按连锁影响顺序同步角色/事件/大纲/正文
```

### 路径 F：事件链调整后同步下游段落
```
用户手动修改 03-events.md（三、重点事件链）→ novel-master 检测变更 或 用户主动说"同步四五六"
→ novel-design 全局内部同步流程
  → 扫描"三"完整状态
  → 对比"四""五""六"
  → 生成差异报告
  → 用户确认后批量重写下游段落（"三"保持不变）
```

## 核心设计原则

### 1. 任意阶段切入
无需从第一步开始。用户已有世界观可直接进入角色设计；已有大纲可直接开始写作；甚至已有草稿也可反向整理。Skill 会读取已有文件作为上下文。

### 2. 任意环节可重复迭代
- 构思报告可随时调整方向（novel-concept 报告迭代模式）
- 设计文件可随时局部修改，**元数据变更时支持完全重写**（novel-design 迭代执行 + 重新生成子流程）
- **`03-events.md` 内部段落联动**：修改"三、重点事件链"后，可触发单事件同步（只改该事件的下游）或全局同步（全量扫描并重写"四""五""六"），保持"三"不变
- 已写章节可无限次生成、润色/迭代修改（novel-chapter-write 迭代规则）
- 审核可无限次复验，不重复已确认结论（novel-review / novel-chapter-write-review / novel-complete-review 复验模式）

### 3. 修改影响可控
修改任何设计文件时，自动检查上下游关联文件的连锁影响，并生成影响报告供用户决策。当用户**直接编辑文件**（不通过 skill）时，`novel-master` 状态扫描会检测到变更并主动提示连锁检查。

**`03-events.md` 特殊规则**：该文件内部采用"事件链（三）→ 对话预设计（四）→ 场景预演（五）→ 逻辑检查（六）"的依赖结构。修改"三"后，skill 会自动扫描并提示同步下游段落，支持**重写**而非局部修补，且"三"的内容始终保持不变。

### 4. 跨章一致性保障
`novel-fingerprint` 为每章生成结构化事实快照（角色状态、物品位置、线索释放）。正式写作模式下，novel-chapter-write **默认**在完成每章后更新指纹，为重构和审核提供事实锚点。

### 5. 用户主导
所有关键决策需用户确认：故事方向、候选方案、修复方案、世界观重构差异报告。

## 协作规则

- **novel-master** 是唯一写入 `project-status.md` 的 skill，负责检测文件变更并提示连锁影响
- **novel-design** 是设计文件（`00-meta.md` ~ `04b-threads.md`）的唯一权威维护者，**支持元数据变更后的世界观完全重写**
- **novel-chapter-write** 基于设计文件生成或修改高质量文学正文写入 `chapters-story/ch-XXX.md`，生成本章指纹。支持基于用户反馈和审核报告的无限次迭代精修
- **novel-character** 负责角色**个体**的声音指纹设计，写入 `02-characters.md`；`novel-chapter-write` 负责**通用对话规则**和按设计执行
- **novel-chapter-write** 可更新 `02-characters.md` 中的「角色状态快照」，但不得修改角色基础设定和 `04-outline.md` 的正式细纲
- **novel-review / novel-chapter-write-review / novel-complete-review** 只读不修改，通过对话交互发现问题
- **novel-fingerprint** 生成并维护指纹文件，其他 skill **只读不写**
- **novel-character-memory** 按章节提取角色视角认知并维护记忆库，其他 skill **只读不写**

--- 

> 📌 **入口建议**：新用户先说"**小说工厂**，现在到哪了"，**novel-master** 会扫描项目状态并推荐下一步使用哪个 skill。

## 渐进式写入的提示词
根据用户指示的章节按照用户的指示补充故事内容，需要按照如下步骤，从补充故事认知到完成故事生成：
0、禁止读取： @design-outline/ch-010.md 
1、分析当前的故事设计： @00-meta.md  @01-world.md  @02-characters.md @03-events.md @04-outline.md 
2、分析本章会涉及到的角色，需要读取角色设定与记忆文件，角色有： 陈默
3、读取需要调整的正文： @chapters-story/ch-010.md
4、定位读取 <> 中间的内容，该中间的内容属于用户指定增加剧情与互动。
5、读取 <> 之前的内容，深入理解发生的事情，为补充内容做准备。
6、如果对5存在疑问，那么需要从1、2种的内容进行分析推理，如果无法推理出来则停止步骤向用户反馈，并告知用户还缺少哪些信息。
7、按照写小说的正文质量对<>种的场景、互动进行推理。
8、审查生成的小说内容：
    - 生成内容是否符合世界观、角色记忆
    - 生成内容是否符合小说质量
    - 生成内容是否能够衔接上文
  如果为否则表示创意生成失败，需要返回7重新处理。


(注意：
    - <>之前的内容属于定稿内容，新增内容必须契合。
    - 如果存在设计冲突，那么以<>中的要求为准。)



## 对话质量优化
```
删除tmp.log，本会话将使用新内容
1、分析故事参与角色
  @characters/苏晓棠.md 
  @characters/陈默.md 
2、分析将被优化的正文 @chapters-story/ch-009.md 中的对话内容。
3、提升对话的文学质量，不能新增或者删除剧情，不能篡改语句的含义与核心。
4、将每处变更通过tmp.log保存下来，需要记录原文、修改后、改动原因。
5、分析tmp.log种的每一处改动，评估改动是否有效，是否存在为了改动而改动，将不合格的改动还原，并解释还原原因。
6、重复步骤3，直到觉得改动已经相当好了，并更新tmp.log为最后的改动日志。
7、重新检查被分析的正文，评估对话质量，不退回到步骤3，直接給处总结。
8、忽略章节字数要求，并通过AGENT.md中的脚本统计中文字数。
```

## 人物动作神态优化
```
删除tmp.log，本会话将使用新内容
1、分析故事参与角色
  @characters/苏晓棠.md 
  @characters/陈默.md 
2、分析将被优化的正文 @chapters-story/ch-008.md 中的对话内容，推理是否需要补充动作、神态描写。
3、提升角色在当前环境下的人物形象，不能删除或者改变对话含义，仅调整、补充神态、动作，新改动禁用比喻、自我解释、精确数字表达。
4、将每处变更通过tmp.log保存下来，需要记录原文、修改后、改动原因。
5、分析tmp.log种的每一处改动，评估改动是否有效，是否存在为了改动而改动，是否存在不能成为亮点的小动作添加，将不合格的改动还原，并解释还原原因。
6、重复步骤3，直到觉得改动已经相当好了，并更新tmp.log为最后的改动日志。
7、重新检查被分析的正文，评估改动质量，不退回到步骤3，直接給处总结。
8、忽略章节字数要求，并通过AGENT.md中的脚本统计中文字数。
```

## 人物小互动优化
```
删除tmp.log，本会话将使用新内容
1、分析故事参与角色
  @characters/苏晓棠.md 
  @characters/陈默.md 
2、分析将被优化的正文 @chapters-story/ch-008.md 中的对话内容。
3、查找感情递增过程中导致情感下滑的点，评估是否需要进行调整；查找对话过程中缺少的互动，评估是否需要加入额外互动让剧情氛围与被烘托得角色更形象，更人性化。
4、将每处变更通过tmp.log保存下来，需要记录原文、修改后、改动原因。
5、分析tmp.log种的每一处改动，评估改动是否有效，是否存在为了改动而改动，将不合格的改动还原，并解释还原原因。
6、重复步骤3，直到觉得改动已经相当好了，并更新tmp.log为最后的改动日志。
7、重新检查被分析的正文，评估改动质量，不退回到步骤3，直接給处总结。
8、忽略章节字数要求，并通过AGENT.md中的脚本统计中文字数。
```

## 标点符号的修复
```
删除tmp.log，本会话将使用新内容
逐行分析 @chapters-story/ch-025.md 中的文字描写：
1、找到如下错误内容，并记录到tmp.log中：
    中文符号使用错误的地方。
    用词错误的地方。
    的、得、地用词错误地地。
    语句错误的地方。
2、审视 tmp.log 中是否存在为了改动而改动的地方，重新评估是否改动有效，移除无效改动。
3、将改动有效的地方应用到正文中。
```


## 其他待模板化的提示词
```
1、了解本章涉及的角色设定 与记忆文件：
@characters/陈默.md  @character-memory/陈默.md 
@characters/刘疤子.md  @character-memory/刘疤子.md 
2、了解故事性质 @00-meta.md 
3、了解整个故事的重要事件 @03-events.md 
4、了解相关章节的细纲 @design-outline/ch-004.md  @design-outline/ch-006.md 
5、了解本次需要调整的章节的细纲草稿 @design-outline/ch-007.md 
6、忽略当前的字数要求，給处一个能够写出丰富故事的第七章细纲。
7、接下来我们针对你给出的细纲进行讨论与重构。
```


1、分析参与角色信息：
 @characters/苏晓棠.md  @character-memory/苏晓棠.md 
 @characters/陈默.md  @character-memory/陈默.md 
 @characters/刘疤子.md  @character-memory/刘疤子.md 
2、分析当前正文 @chapters-story/ch-007.md
3、分析当前细纲 @design-outline/ch-007.md
4、以当前的正文故事为骨架、依据，进一步挖掘可以展开的有价值互动，并保存到 tmp.log中
5、分析 tmp.log 种的每一处改动，评估改动是否有效，是否存在为了改动而改动，将不合格的改动还原，并解释还原原因。
6、重复步骤 4，直到觉得改动已经相当好了，并更新tmp.log为最后的改动日志。
7、重新检查 当前正文的故事质量，不退回到步骤4，直接給处总结。
8、通过AGENT.md中的脚本统计中文字数，忽略本章的字数要求，只考虑互动点的质量，不考虑字数。



## chatgpt润色
上传章节文件后，使用下面的提示词。

```
将贴合原文悬疑诡异的基调，保留原有剧情脉络、人物人设和核心伏笔，细化场景氛围、心理活动、动作细节，补充适配情节的过渡内容，补足字数同时让剧情更饱满流畅。
注意，这是25章节故事中的其中一个章节。
```