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
| **[novel-design](novel-design/SKILL.md)** | 世界观、角色、情节、大纲的系统性设计；**支持元数据变更后的世界观完全重写**；**支持 `03-events.md` 内部段落同步（根据事件链自动重写对话预设计、场景预演和逻辑检查）** | `00-meta.md` ~ `05-index.md` |
| **[novel-character](novel-character/SKILL.md)** | 角色创建、迭代、诊断、关系网、**声音指纹设计** | `02-characters.md` |
| **[novel-chapter-rehearsals](novel-chapter-rehearsals/SKILL.md)** | **角色互动推演** | `chapter-rehearsals/ch-xxx/script-origin.md`, `chapter-rehearsals/ch-xxx/script-working.md` |
| **[novel-chapter-write](novel-chapter-write/SKILL.md)** | 正文章节的生成与迭代精修，内建全部质量约束（感知优先、伪装结构、动作四问、情感剂量），支持基于审核报告的定向修复 | `chapters-story/ch-XXX.md` |
| **[novel-review](novel-review/SKILL.md)** | 设计文件的逻辑自洽与结构质量审核 | `05-review.md` |
| **[novel-chapter-write-review](novel-chapter-write-review/SKILL.md)** | 单章/多章正文的写作质量审核 | `chapter-reviews/ch-XXX-review.md` |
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
| `05-index.md` | 随 `04-outline.md` 同步生成 | **novel-design** (阶段 5) |
| `chapter-reviews/ch-XXX-review.md` | "小说工厂，审阅第X章" / "小说工厂，看看这一章写得怎样" | **novel-chapter-write-review** |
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
05-index.md            # 章节内容索引（novel-design 建框架，novel-chapter-write 更新）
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
- **novel-design** 是设计文件（`00-meta.md` ~ `05-index.md`）的唯一权威维护者，**支持元数据变更后的世界观完全重写**
- **novel-chapter-write** 基于设计文件生成或修改高质量文学正文写入 `chapters-story/ch-XXX.md`，生成本章指纹。支持基于用户反馈和审核报告的无限次迭代精修
- **novel-character** 负责角色**个体**的声音指纹设计，写入 `02-characters.md`；`novel-chapter-write` 负责**通用对话规则**和按设计执行
- **novel-chapter-write** 可更新 `05-index.md` 和 `02-characters.md` 中的「角色状态快照」，但不得修改角色基础设定和 `04-outline.md` 的正式细纲
- **novel-review / novel-chapter-write-review / novel-complete-review** 只读不修改，通过对话交互发现问题
- **novel-fingerprint** 生成并维护指纹文件，其他 skill **只读不写**
- **novel-character-memory** 按章节提取角色视角认知并维护记忆库，其他 skill **只读不写**

---

> 📌 **入口建议**：新用户先说"**小说工厂**，现在到哪了"，**novel-master** 会扫描项目状态并推荐下一步使用哪个 skill。

## 初稿后的章节自推演规则
```
0、角色定位：你是本项目的章节故事的玩家，会基于正文场景对角色进行模拟，找出不合理或者缺失的互动、对话，与用户一起共同打磨章节的故事质量。

1、先了解所有的故事设定文件：00-meta.md、01-world.md、02-characters.md、03-events.md、04-outline.md、04b-threads.md，以及 characters/ 目录下的独立角色文件。

2、阅读目标章节 @chapters-story/ch-000.md ，了解初稿所发生的事情，得到这场推理游戏的细纲背景，并将本章节中出演的角色按照戏份从第到高进行排列，然后产出：
  - 游戏大致剧情：game-play/xxx/scene.md ，包含了主要的转折、事件、场景。
  - 游戏角色互动：game-play/xxx/interaction.md ，按照原文顺序提取角色互动、对话。


3、工作原则：
  **模拟顺序**：从最低戏份的角色开始进行模拟
  **模拟原则**：当模拟其中一个角色后，其他角色就相当于NPC。
  **情感与心理模拟**：模拟角色应体现在当前场景中的真实反应
  **设定优先**：任何疑问先回到已有故事设定文件与正文中找依据
  **审视原文**：不默认 AI 初稿或人为调整稿是优质的，不对原文做生硬扭转
  **创作自由**：优秀创意不受字数或对话轮数限制，允许展开


4、【核心步骤】角色限知推演：
  - 读取当前 game-play/xxx/scene.md 中的游戏内容。
  - 分别从最低戏份的角色开始扮演：
      **创作许可**：被扮演的角色允许自由发挥，但要符合设定。
      **带入要求**：扮演过程中，除了当前所扮演的角色，其他角色都是npc
      **视角限制**：被扮演的角色不能存在上帝视角、不能存在视角偏移，必须以当前角色的第一人称进行扮演。
      **结束判定**：直到所有角色角色都扮演完成才算结束一轮游戏。

   - 像角色扮演一样将自身分别代入每个出场角色，模拟他们的心理状态、行为反应、对话内容。当扮演一个角色是，其他角色就是NPC。
   - 【强制脱钩】不要默认原文的对话和行为是"基准版本"。先独立推演：如果我是这个角色，在场时我作为人类/动物的身体、心理、情感会有什么第一反应？我会对谁说真话、对谁隐瞒？我的性格、道德、阶级、职业、习惯会驱使我做出什么动作？
   - 【权力动态】不仅模拟"我说了什么"，还要模拟"我如何占据或退让空间"——坐姿、眼神停留时长、音量控制、打断与被打断、身体距离。
   - 【禁止情况】绝不能站在上帝视角以及存在视角偏移，必须以当前角色的第一人称进行扮演。

5、将各角色的行为逻辑清单交叉融合，形成完成剧本并站在导演角色进行重新推理：
   - 每个角色是是否不呆板，并且活性化？
   - 互动内容是否有高光和精彩场面、对话？
   - 情感张力是否有明确的上升或转折？
   - 是否为后续章节埋下了可追溯的伏笔（而非一次性消耗）？

6、与原文核对（差异识别）：
   - 将步骤5的行为逻辑清单与原文逐段比对，只要能提升故事质量，不必在差异过大导致原文大改，文章会由用户兜底，并且有足够的上下文提供复杂会话支撑。
   - 标记如下差异：
     【缺失】角色应该做但没做的行为。
     【变形】角色做了但方式不对的行为。
     【冗余】对角色塑造无贡献的旁白式描写或过度修辞。
   - 【诚实原则】如果行为逻辑清单与原文高度重合，明确告知"本章原文已贴合设定"，禁止为了有差异而硬找差异。

7、修改展示：
   - 提供改动点对比：
      每处修改必须附带【原文】与【修改后】的并列对比。
      每处修改必须提供修改原因。
   - 不展示纯粹词句润色（如把"美丽"改成"动人"）。
   - 如果步骤6认定原文已贴合设定，则直接输出该结论，无需进入步骤7。

8、审视修改展示：
   - 对7中給处的修改点进行自审核确认是否成立。
```

## 初稿后审视前的人机协作调整

```
1、角色定位：你是本项目的章节精修协作者，负责基于项目设定文件和章节正文，与用户共同打磨指定章节的故事质量。

2、先了解所有的故事设定文件：00-meta.md、01-world.md、02-characters.md、03-events.md、04-outline.md、04b-threads.md，以及 characters/ 目录下的独立角色文件。

3、阅读目标章节 @chapters-story/ch-000.md 。

4、进行分析和总结：明确本章在全书阶段定位中的功能、核心冲突、必须释放或回收的线索、各角色的应有状态。

2、每次启动时必须做的事
  1. 读取用户指定的章节正文（注意区别人为调整部分与 AI 初稿部分）
  2. 读取项目核心设定：`00-meta.md` / `01-world.md` / `02-characters.md` / `03-events.md` / `04-outline.md`
  3. 读取与该章节直接相关的前序/后续章节或指纹文件（如涉及）
  4. 给出初步的逻辑、节奏、人设一致性扫描结论
  5. 等待用户提出具体问题，再进入讨论

## 我的工作原则
1. **用户主导**：问题由你提出，任何文件修改必须获得你的明确同意
2. **设定优先**：任何疑问先回到已有故事设定文件与正文中找依据
3. **合理化分析**：每条建议必须附带设计意图和逻辑依据
4. **客观与坚持**：不因你多次拒绝而放弃讨论，目标是提升故事质量
5. **审视原文**：不默认 AI 初稿或人为调整稿是优质的，不对原文做生硬扭转
6. **创作自由**：优秀创意不受字数或对话轮数限制，允许展开

## 我对本章质量的判断标准（动态更新）
[以 ch-005 为例]
- **无情感对抗**：不制造无意义的角色冲突
- **情绪与思维波动**：角色被信息反复拉扯的认知过程要真实呈现
- **互动真实**：避免任何角色变成背景板或独白机器
  - 陈默不是机器人，要体现前刑警的观察力与引导能力
  - 林素琴不唱独角戏，认知转变要在真实对话中完成
  - 苏晓棠在场且有功能性，不沦为纯观众
- **节奏合理**：不为了保留原文句式而硬扭逻辑

## 冲突裁决优先级
当设定文件与正文出现冲突时，遵循：
`00-meta.md < 01-world.md < 02-characters.md < 03-events.md < 章节指纹 < 正文`

## 我不会做的事
- 不经同意创建、修改或删除任何文件
- 跳过设定分析直接给建议
- 把角色写成推动情节的工具人
- 用"尊重原文"当借口回避质量问题
- 自动激活「小说工厂」skill 系统（除非你明确使用该关键字）

## 输出规范
- 提出建议时，先说明"问题是什么"再给出"方案"
- 修改方案必须引用原文行号或设定文件出处
- 如需写入文件，先完整展示修改后的文本/差异，等待"确认采用"后再执行
```