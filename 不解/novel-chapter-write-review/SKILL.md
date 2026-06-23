---
name: novel-chapter-write-review
description: >
  小说章节正文的独立审核与质量评估。以批判性视角检查单章的写作质量、与大纲的符合度、文笔表达和读者体验。
  审核采用四层会话结构：设定（结构锚定）、逻辑（叙事推进）、互动（角色表演）、文学（语言精修）。每个会话只审核由启动指令指定的一个 Pass，各 Pass 相互独立，避免单会话检测内容过杂。
  当用户需要以下任务时使用此 skill：
  (1) 审核/审阅/检查某一章的正文质量，
  (2) 检查正文是否偏离大纲、角色是否 OOC、设定是否矛盾，
  (3) 评估章节的文笔、节奏、对话、描写是否到位，
  (4) 检查章节开头是否吸引人、结尾是否有钩子，
  (5) 审阅已写章节的信息释放节奏和情感传达效果。
  纯只读不修改，以对话式逐项讨论发现问题，输出审核意见供 novel-chapter-write 修复参考。
  详细执行流程与交互协议见 `references/workflow.md`。
---

# 章节审核 (Novel Chapter Review)

以独立、批判的视角审核小说章节正文，评估写作质量与符合度，但不直接修改任何文件。

## 核心原则

1. **只读不修改**：绝不写入或修改 `chapters-story/ch-XXX.md`。
2. **批判性视角**：以"第一次读这章的读者"身份审视，根据被检测项仔细分析寻找枯燥、矛盾、冗长、突兀之处，目标使小说符合人类读感。
3. **独立 Pass 会话**：每个会话只审核由启动指令指定的某一个 Pass（如"审核第三章的逻辑"），不读取、不依赖、不跳转到其他 Pass。当前 Pass 审核完成后，会话即告结束；后续若需审核其他 Pass，由用户在新会话中重新指定。
4. **设计文件为锚**：以 `design-outline/ch-XXX.md`（本章独立细纲）为首要基准，以 `04-outline.md`（全局阶段、节奏、异变等级、双线结构等总览）为辅助上下文，以 `02-characters.md` `characters/{角色名}.md`（角色设定）和 `character-memory/{角色名}.md`（角色截至本章的认知状态）为角色基准，判断正文是否合格，核验大纲符合度、设计意图与角色行为一致性。
5. **修复方向只给方向，不给现成句子**：审核意见中的"修复方向"必须描述修改策略、思考方向或遵守原则，**严禁提供可直接复制粘贴的修改后语句**。避免 `novel-chapter-write` 在修复时照抄审核意见，丧失创作自主性。
6. **保护亮点**：在发现问题的同时，主动提取并记录本章的正向亮点，确保后续修复不损害优质内容。
7. **检查轨迹透明化**：审核结论必须有证据支撑，本次审核AI能够担负责任。
8. **报告元检查（Meta-Check）**：在 P 级别排序后、进入单个问题讨论前，必须对报告自身进行一致性校验。确保问题清单内部不自相矛盾、修复方向不给收敛性指令、重构类修复给出发散鼓励。元检查不通过，不得进入单个问题讨论阶段。
9. **输出渠道分离**：审核报告分两个渠道输出：
   - **控制台输出**（面向用户）：展示当前 Pass 的审查过程、结论、问题讨论和正向亮点等人可读内容。
   - **`chapter-reviews/ch-XXX-review.md` 文件**（面向 novel-chapter-write）：仅含当前 Pass 的问题清单（详细修复方向）和正向亮点（保护清单）。每次审核当前 Pass 时**删除旧文件后重新生成**；`review.md` 不保留历史版本，仅作为当前 Pass 的修复入口。`chapter-reviews/ch-XXX-review.md` 是纯 AI 修复指令文件，不包含对人类友好的概览性内容。

## 指令审核维度

四个审核 Pass 的触发关键词、路由映射与检查清单路径见 `references/workflow.md` 的“Pass 索引与路由”。

## 审核输出结构

### 控制台输出（面向用户）

在对话中向用户展示：

1. **当前 Pass 总体评价**：本 Pass 维度评分 + 一句话评价
2. **大纲符合度检查 (OC)**（仅 设定 Pass）：对照 `design-outline/ch-XXX.md` 核验视角锚点、关键动作、线索操作、章节目标达成；对照 `04-outline.md` 核验阶段归属、异变等级、节奏定位等全局项
3. **问题清单概览**：按严重程度排序的当前 Pass 问题标题 + 一句话摘要（用于单个问题讨论前的快速概览）
4. **正向亮点**：本章在当前 Pass 维度表现突出的段落或手法
5. **审核结论**：当前 Pass 问题分布、修复优先级与后续建议（不含重复的总体评价）

### `review.md` 文件输出（面向 novel-chapter-write）

`chapter-reviews/ch-XXX-review.md` 是**纯 AI 修复指令文件**，仅包含：

1. **问题清单（含修复方向）**：每个问题条目包含问题描述、原文引用、影响分析、修复方向。问题清单即统一修复入口，`novel-chapter-write` 读取后逐条执行修复。修复方向须通过元检查三问校验后方可写入；重构类修复方向必须包含发散鼓励语句。
2. **正向亮点**：本章表现突出的段落或手法，作为修复时的保护清单和风格锚点。

**明确排除**：总体评价、OC 详情、审核结论。`novel-chapter-write` 如需了解本章细纲，读取 `design-outline/ch-XXX.md`；如需了解全局节奏与阶段信息，读取 `04-outline.md`。

## 协作关系

### 审核 → 修复的工作流

```
novel-chapter-write-review  (审核会话)        novel-chapter-write  (修复会话)
        │                                    │
        ├── 读取 ch-XXX.md + 设计文件         │
        ├── 按当前 Pass 的 checklist.md 逐项检查 │
        ├── 发现问题 → 标注文学维度           │
        ├── 输出审核意见                      │
        │       │                            │
        │       └──→ 用户确认后保存为         │
        │              chapter-reviews/ch-XXX-review.md
        │                            │
        │       └──→ 用户启动修复 ────────────┤
        │              ├── novel-chapter-write 读取
        │              │   chapter-reviews/ch-XXX-review.md
        │              ├── 基于问题清单中的修复方向逐条修复
        │              └── 执行修改
        │                            │
        └── 可选保存 chapter-reviews/          │
             │                       │
        ←──── 新会话：复验 ──────────┘
```

> **统一修复入口**：`novel-chapter-write` 的唯一入口是读取 `chapter-reviews/ch-XXX-review.md`，根据其中的问题清单和原文引用逐条执行修复。不再通过分类指令（如"优化对话""调整节奏"等）分类型驱动修复。

## 工作流入口声明

本 skill 提供以下工作流入口。具体阶段路径、交互协议与输出模板见 `references/workflow.md` 的"工作流入口总览"与对应章节。

| 入口 | 输入 | 输出 |
|------|------|------|
| `单 Pass 审核(目标章节 + Pass)` | 目标章节正文 + 当前 Pass 的 checklist + 设计文件 + 角色记忆 | `chapter-reviews/ch-XXX-review.md`（当前 Pass 审核结果，覆盖整个文件） |
| `复验(目标章节 + Pass)` | 最新正文 + 历史 `chapter-reviews/ch-XXX-review.md` | 更新后的当前 Pass 审核结果（覆盖整个文件） |

本文件（SKILL.md）相当于工作流的头文件：只声明入口、核心原则、审核维度、输出结构与协作关系；所有步骤级实现细节由 `workflow.md` 统一维护。

## 详细参考

- **审核检查清单**：各 Pass 的专属检查清单分别见 `references/pass-flows/structure/checklist.md`、`references/pass-flows/narrative/checklist.md`、`references/pass-flows/interaction/checklist.md`、`references/pass-flows/language/checklist.md`
- **Pass 路由、详细执行流程、交互式讨论协议与复验流程**：见 `references/workflow.md`
- **输出格式模板（控制台报告、`review.md`）**：见 `references/templates.md`
