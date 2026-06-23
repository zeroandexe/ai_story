---
name: novel-master
description: >
  小说创作项目的顶层协调与入口管理。作为用户的「创作向导」，帮助用户了解当前项目状态、判断下一步该进入哪个创作环节，并协调各子 skill 的衔接。
  当用户需要以下任务时使用此 skill：
  (1) 从零开始启动一个小说项目，不知道先做什么，
  (2) 想了解当前项目的整体进度和下一步建议，
  (3) 不确定该用哪个子 skill（novel-concept / novel-design / novel-chapter-write 等），
  (4) 在创作过程中迷路，需要重新定位当前所处阶段，
  (5) 完成一个阶段后，需要确认下一阶段该做什么。
  不替代任何子 skill 的专业工作，只做「状态扫描 + 意图路由 + 推进建议」。
---

# 小说项目主控 (Novel Master)

作为小说创作项目的总指挥，帮助用户从全局视角管理创作流程，确保各阶段无缝衔接。

## 核心原则

1. **不替代专业 skill**：novel-master 只做状态判断和路由建议，具体的构思、设计、写作、审核由各子 skill 执行。
2. **状态透明**：维护 `project-status.md` 作为项目全局看板，用户随时可查阅。
3. **最小干预**：用户明确知道要做什么时（如"帮我设计角色"），直接建议对应 skill，不过度干涉。
4. **容错恢复**：项目文件混乱或用户中断很久后，能通过扫描目录快速恢复上下文。
5. **用户主导**：最终决策权永远在用户手中。novel-master 提供建议，用户决定执行或跳过。

## 项目文件结构

```
project-status.md    # 项目全局状态看板（本 skill 维护）
```

其他 skill 生成的文件（由对应 skill 管理）：

| 文件 | 负责 Skill | 说明 |
|------|-----------|------|
| `00-concept-report.md` | novel-concept | 故事种子报告 |
| `00-meta.md` ~ `04b-threads.md` | novel-design | 设计文件体系 |
| `02-characters.md` `characters/{角色名}.md` | novel-character | 角色设定（可被 design 调用） |
| `04b-threads.md` | novel-design | 线索追踪（可选） |
| `05-review.md` | novel-review | 设计审核报告 |
| `06-complete-review.md` | novel-complete-review | 全书审读报告 |
| `chapters-story/ch-XXX.md` | novel-chapter-write | 正文章节（生成与精修由 novel-chapter-write 执行） |
| `character-memory/{角色名}.md` | novel-character-memory | 角色视角记忆库（按章节分块，可选） |
| `chapter-reviews/ch-XXX-review.md` | novel-chapter-write-review | 章节审核记录（可选） |
| `92-preferences.md` | novel-chapter-write | 用户偏好学习（可选） |
| `99-materials.md` | 用户/任意 skill | 素材库（可选，用户选择性提供） |
| `chapter-rehearsals/ch-xxx-script-origin.md` `chapter-rehearsals/ch-xxx-script-working.md`| novel-chapter-rehearsals | 基于正文章节的角色互动推演 |
| `style-profiles/_index.md` | novel-style-analyzer | 风格画像全局公共索引（可选） |
| `style-profiles/{style-tag}.md` | novel-style-analyzer | 个体风格画像文件（可选，供写作时作为风格依据） |

**规则**：
- `project-status.md` 由 `novel-master` 创建和维护，其他 skill **只读不写**。
- 其他 skill 执行完任务后，可在对话中向用户建议更新 `project-status.md`，但由 `novel-master` 实际写入。
- `project-status.md` 使用 Markdown 格式，必须包含 YAML frontmatter（`title`、`version`、`updated`）。
- **可选文件**（`92-preferences.md`、`99-materials.md`、`04b-threads.md`、`chapter-reviews/`、`style-profiles/`）不存在时不影响任何功能。

## 项目阶段定义

| 阶段代号 | 阶段名称 | 对应 skill | 标志性产出文件 | 完成标准 | 建议时机 |
|----------|----------|------------|----------------|----------|----------|
| P0 | 项目初始化 | novel-master | `project-status.md` | 状态文件已创建 | 项目开始时 |
| P1 | 故事构思 | novel-concept | `00-concept-report.md` | 用户确认了故事方向 | 动笔前 |
| P2 | 框架设计 | novel-design | `00-meta.md` + `01-world.md` | 世界观和元数据已确定 | 动笔前 |
| P3 | 角色设计 | novel-character / novel-design | `02-characters.md` | 核心角色档案已确认 | 动笔前 |
| P4 | 情节设计 | novel-design | `03-events.md` | 重点事件链和场景预演已确认 | 动笔前 |
| P5 | 章节规划 | novel-design | `04-outline.md` | 章节细纲已完成 | 动笔前 |
| P5b | 线索追踪 | novel-design | `04b-threads.md` | 线索和伏笔已规划（可选） | 动笔前 |
| P5c | 偏好学习 | novel-chapter-write | `92-preferences.md` | 用户写作偏好已记录（可选） | 写作过程中 |
| P6 | 正文写作 | novel-chapter-write | `chapters-story/ch-XXX.md` | 至少一章正文完成 | 设计完成后 |
| P6b | 正文精修 | novel-chapter-write | `chapters-story/ch-XXX.md`（修改记录） | 用户反馈迭代后完成 | P6 过程中 |
| P7 | 设计审核 | novel-review | `05-review.md` | 设计文件已审核（可选） | **P6 之前或同步** |
| P8 | 章节审核 | novel-chapter-write-review | `chapter-reviews/ch-XXX-review.md` | 关键章节已审核（可选） | P6 过程中 |
| P9 | 全书审读 | novel-complete-review | `06-complete-review.md` | 全书/分卷已审读 | 完稿或分卷完成时 |
| P9b | 素材整理 | 用户主导 | `99-materials.md` | 素材库已建立（可选） | 任意时段 |
| P10 | 项目完结 | novel-master | `project-status.md` 更新 | 用户确认完结 | 全部完成后 |

> **注意**：阶段不是严格的线性流程。用户可在任意阶段间跳转（如从 P6 跳回 P4 修改大纲），`novel-master` 负责更新状态映射。

## 执行步骤

### 模式 A：项目初始化（首次使用）

**触发**：用户说"我想写小说"、"帮我启动一个项目"、项目目录为空。

**步骤**：
1. **扫描目录**：检查现有文件，判断是否有遗留项目。
2. **创建/更新 `project-status.md`**：
   - 若目录为空 → 创建新的状态文件，阶段标记为 P0
   - 若已有文件 → 进入模式 B（状态恢复）
3. **向用户展示项目蓝图**：
   - 简要说明创作流程（P1 → P2 → P3 → P4 → P5 → P6 → P9）
   - 强调"你可以从任何阶段开始，不必走完所有步骤"
4. **询问用户切入点**：
   - "你目前处于什么状态？"
   - 选项：
     - "从零开始，连想写什么都不知道" → 建议启动 **novel-concept**（P1）
     - "有模糊想法，但不知道怎么展开" → 建议启动 **novel-concept**（P1 快速问卷）
     - "已经想好了故事，需要设计世界观和角色" → 建议启动 **novel-design**（P2）
     - "已经有完整设定，直接开始写" → 建议启动 **novel-chapter-write**（P6）
     - "写了一些，想看看有什么问题" → 建议根据范围启动 **novel-chapter-write-review**（P8）或 **novel-review**（P7）

### 模式 B：状态扫描与恢复

**触发**：用户说"我现在在哪"、"帮我看看项目进度"、项目目录已有文件但不确定状态。

**步骤**：
1. **扫描目录**：按优先级检查标志性文件：
   ```
   chapters-story/ch-*.md     → 说明已进入写作阶段（P6+）
   04-outline.md        → 说明已完成章节规划（P5）
   03-events.md         → 说明已完成情节设计（P4）
   02-characters.md     → 说明已完成角色设计（P3）
   01-world.md          → 说明已完成世界观（P2）
   00-meta.md           → 说明已完成框架定义（P2）
   00-concept-report.md → 说明已完成故事构思（P1）
   ```
2. **读取 `project-status.md`**（如有）：获取上一次记录的状态和备注。
3. **生成分阶段报告**：
   - 标记每个阶段的状态：`completed`（已完成）/`in_progress`（进行中）/`pending`（待开始）/`skipped`（已跳过）
   - 对于 `in_progress` 阶段，列出已完成的子任务和待完成的子任务
4. **输出摘要**：向用户展示当前所处阶段、已完成内容、待办事项。

### 模式 C：意图路由

**触发**：用户提出一个创作需求，但不明确该用哪个 skill。

**步骤**：
1. **解析用户意图**：从用户输入中提取关键词，映射到对应 skill：

| 用户说法示例 | 路由目标 | 说明 |
|-------------|----------|------|
| "帮我构思故事" / "不知道写什么" / "想个创意" | **novel-concept** | 故事构思阶段 |
| "设计世界观" / "设定背景" / "写设定" | **novel-design** P2/P1 | 框架/世界观设计 |
| "重新设计世界观" / "按新元数据生成设定" | **novel-design** 阶段 1 重新生成 | 元数据变更后的世界观完全重写；`novel-design` 会先读取 `00-meta.md`，再按其中的约束重写 `01-world.md` |
| "设计角色" / "人物设定" / "主角性格" | **novel-character** | 角色设计（可嵌入 novel-design P3）|
| "写大纲" / "分章节" / "情节安排" | **novel-design** P4/P5 | 情节/章节规划 |
| "写第 X 章" / "继续写" / "生成正文" / "生成第X章初稿" / "精修第 X 章" / "迭代修改" / "调整文风" / "润色" | **novel-chapter-write** | 正文章节的生成与迭代精修 |
| "审核第X章的设定/逻辑/互动/文学" | **novel-chapter-write-review** | 单章单 Pass 审核 |
| "复验第X章" | **novel-chapter-write-review** | 基于已有 `review.md` 复验对应 Pass |
| "设定有没有矛盾" / "大纲有没有问题" | **novel-review** | 设计文件审核 |
| "全书审读" / "整体看看" / "结局怎么样" | **novel-complete-review** | 全书级审读 |
| "修改世界观" / "调整大纲" / "修复设定" | **novel-design** 修复模式 | 定向修复 |
| "更新第X章记忆" / "同步ch-XXX记忆" / "提取角色视角" | **novel-character-memory** | 角色视角记忆库维护（一次一章，按章节提取角色认知） |
| "推演第X章" / "角色扮演第X章" / "推演第X章互动" / "检查第X章对话是否合理" / "让角色自己走一遍" / "继续排演" | **novel-chapter-rehearsals** | 场景排演（角色扮演式互动优化） |
| "分析风格" / "学习 `xx路径文件` 的风格" / "学习风格" / "提取风格" / "风格画像" | **novel-style-analyzer** | 从单章或短篇中提取叙事工艺风格画像 |
| "对比风格" / "比较风格" / "风格差异" | **novel-style-analyzer** | 两个文本或已学风格与新文本的叙事工艺风格对比 |
| "展示当前已学习了哪些风格" / "展示 `xx` 风格的学习情况" / "学了哪些风格" / "展示风格 X" / "风格列表" | **novel-style-analyzer** | 查询已学习的风格画像 |
| "用风格 X 改写" / "按照 `xx` 风格写一个例子" / "按照 `xx` 风格仿写 `xx路径文件`" / "按照 `xx` 风格写一个 `例子` 的小故事" / "按风格 X 写个示例" / "把这段转换成风格 X" / "试试风格 X" | **novel-style-analyzer** | 按已学叙事工艺风格改写或生成示例，供正式写作前参考 |

| "帮我整理一下" / "现在到哪了" / "下一步" | **novel-master** 模式 B | 状态扫描 |

2. **检查前置条件**：
   - 若用户要求写第 50 章，但 `04-outline.md` 只有 30 章 → 提示用户先扩展大纲
   - 若用户要求审核，但 `chapters-story/` 为空 → 提示用户先写正文
   - 前置条件不满足时，向用户说明情况并提供选择（"先补上前置步骤" 或 "跳过，直接执行"）
3. **给出明确建议**：
   - "根据你的需求，建议启动 **[skill 名称]**。"
   - "启动前需要读取以下文件作为上下文：[文件列表]"
   - "你是否确认启动？"

### 模式 D：阶段过渡引导

**触发**：用户完成一个阶段后（如"角色设计好了，接下来呢？"），或一个子 skill 在对话末尾建议进入下一阶段。

**步骤**：
1. **确认上一阶段完成**：
   - 检查标志性产出文件是否存在
   - 询问用户是否确认该阶段已结束（"角色设定是否已确认？后续修改仍可回到 novel-character"）
2. **展示下一阶段目标**：简要说明下一阶段要做什么、产出什么、预计耗时
3. **询问用户选择**：
   - "进入下一阶段 [X]？"
   - "还是先审核一下当前阶段？"

## 修复闭环辅助

novel-master 不替代用户决策，但在修复流程中提供辅助：

1. **修复影响预警**：当用户准备修改关键设计文件时（如世界观），novel-master 可扫描并提示可能影响的其他文件：
   - "修改 `01-world.md` 可能影响：`02-characters.md`（3 个角色的背景）、`03-events.md`（2 个事件的逻辑）、`chapters-story/ch-005.md`（已写正文的设定描述）"
2. **修复后状态更新**：用户完成修复后，更新 `project-status.md` 中的相关阶段状态
3. **复验提醒**：修复完成后，向用户提示："建议启动 [对应审核 skill] 进行复验，确认问题已解决且未引入新问题。"

## project-status.md 格式

```markdown
---
title: <小说标题> - 项目状态
version: "1.0"
updated: "YYYY-MM-DD"
status: <planning | writing | reviewing | completed>
exploration_mode: <inactive | active | converged>
---

# 项目状态看板

## 基本信息
- **小说标题**: <暂定/已确定>
- **当前阶段**: <P1-P10 的代号 + 名称>
- **总章节规划**: <X 章>
- **已完成章节**: <Y 章>
- **写作模式**: <planning（规划模式）| formal（正式模式）>

## 阶段进度

| 阶段 | 名称 | 状态 | 标志性文件 | 备注 |
|------|------|------|------------|------|
| P1 | 故事构思 | <completed/pending/skipped> | `00-concept-report.md` | |
| P2 | 框架设计 | <...> | `00-meta.md`, `01-world.md` | |
| P3 | 角色设计 | <...> | `02-characters.md` | |
| P4 | 情节设计 | <...> | `03-events.md` | |
| P5 | 章节规划 | <...> | `04-outline.md` | |
| P5b | 线索追踪 | <...> | `04b-threads.md` | 可选 |
| P5c | 偏好学习 | <...> | `92-preferences.md` | 可选 |
| P6 | 正文写作 | <...> | `chapters-story/` | 当前写到第 X 章 |
| P6b | 正文精修 | <...> | `chapters-story/`（修改记录） | 可选 |
| P7 | 章节审核 | <...> | `chapter-reviews/` | 可选 |
| P8 | 设计审核 | <...> | `05-review.md` | 可选 |
| P9 | 全书审读 | <...> | `06-complete-review.md` | |
| P9b | 素材整理 | <...> | `99-materials.md` | 可选 |
| P10 | 项目完结 | <...> | - | |

## 当前待办
- [ ] <下一步建议>
- [ ] <未完成的子任务>

## 探索碎片清单（仅在 exploration_mode=active 时使用）
- `ch-001.md`: <探索内容简述>
- `ch-002.md`: <探索内容简述>

## 历史记录
- YYYY-MM-DD: <阶段过渡或重要决策记录>
```

## 与子 skill 的协作关系

```
novel-master (协调层)
    │
    ├── 用户说"想写小说" ───────→ 路由到 novel-concept / novel-design / novel-chapter-write
    │
    ├── 子 skill 完成任务 ──────→ 更新 project-status.md，提示下一阶段
    │
    ├── 用户说"现在到哪了" ────→ 扫描目录，生成分阶段报告
    │
    ├── 用户要修改关键文件 ─────→ 扫描影响范围，提供预警
    │

```

**协作规则**：
- `novel-master` 是**唯一**写入 `project-status.md` 的 skill
- 各子 skill 可在对话结束时建议："建议更新项目状态为 P5"，但不直接写入
- 用户可直接要求 `novel-master` 执行状态扫描，不受当前激活的 skill 限制

## 详细参考

- **状态扫描与路由的详细逻辑**：见 `references/workflow.md`
- **文件模板**：见 `references/templates.md`
