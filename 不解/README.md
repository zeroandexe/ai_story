# 小说创作 Skill 套件

一套模块化、可迭代的小说创作辅助技能，覆盖从灵感构思到全书审读的完整创作流程。

---

## 套件概览

```
┌─────────────────────────────────────────────────────────────┐
│                    novel-master (协调层)                     │
│         状态管理 · 意图路由 · 阶段过渡 · 探索收敛              │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
  ┌──────────┐        ┌──────────┐          ┌──────────┐
  │ 构思阶段  │        │ 设计阶段  │          │ 写作阶段  │
  │ novel-   │        │ novel-   │          │ novel-   │
  │ concept  │───────▶│ design   │─────────▶│ write    │
  └──────────┘        └──────────┘          └──────────┘
                             │                     │
                             ▼                     ▼
                      ┌──────────┐          ┌──────────┐
                      │ 角色专门  │          │ 审核阶段  │
                      │ novel-   │          │ novel-   │
                      │ character│          │ review   │
                      └──────────┘          └──────────┘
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
```

## 8 个 Skill 的职责

| Skill | 核心职责 | 产出文件 |
|-------|---------|---------|
| **[novel-master](novel-master/SKILL.md)** | 项目协调、状态看板、阶段路由、探索收敛 | `project-status.md` |
| **[novel-concept](novel-concept/SKILL.md)** | 故事构思、DNA检测问卷、灵感收敛 | `00-concept-report.md` |
| **[novel-design](novel-design/SKILL.md)** | 世界观、角色、情节、大纲的系统性设计 | `00-meta.md` ~ `05-index.md` |
| **[novel-character](novel-character/SKILL.md)** | 角色创建、迭代、诊断、关系网、声音设计 | `02-characters.md` |
| **[novel-write](novel-write/SKILL.md)** | 章节写作、润色、探索写作、批量同步 | `chapters/ch-XXX.md` |
| **[novel-review](novel-review/SKILL.md)** | 设计文件的逻辑自洽与结构质量审核 | `05-review.md` |
| **[novel-chapter-review](novel-chapter-review/SKILL.md)** | 单章/多章正文的写作质量审核 | `reviews/ch-XXX-review.md` |
| **[novel-complete-review](novel-complete-review/SKILL.md)** | 全书/分卷的宏观审读与闭环检查 | `06-complete-review.md` |

## 文件体系

创作过程中会生成以下文件：

```
project-status.md      # 项目全局状态看板（novel-master 维护）
00-concept-report.md   # 故事种子报告（novel-concept）
00-meta.md             # 项目元数据（novel-design）
01-world.md            # 世界观设定（novel-design）
02-characters.md       # 角色设定（novel-character / novel-design）
03-events.md           # 重点事件链（novel-design）
04-outline.md          # 章节细纲（novel-design）
04b-threads.md         # 线索追踪表（novel-design，可选）
05-index.md            # 章节内容索引（novel-design 建框架，novel-write 更新）
chapters/
  ch-001.md            # 章节正文（novel-write）
  ch-002.md
reviews/
  ch-001-review.md     # 章节审核记录（novel-chapter-review，可选）
92-preferences.md      # 用户偏好学习（novel-write，可选）
99-materials.md        # 素材库（用户维护，可选）
```

## 使用路径

### 路径 A：从零开始（推荐）
```
novel-master 启动 → novel-concept 构思 → novel-design 设计 → novel-write 写作 → novel-complete-review 审读
```

### 路径 B：已有想法，直接设计
```
novel-master 启动 → novel-design 阶段 0~5 → novel-write 写作
```

### 路径 C：边写边探索
```
novel-master 启动（标记探索模式）→ novel-write 探索写作 → novel-master 探索收敛 → novel-design 完善 → novel-write 正式写作
```

### 路径 D：已有草稿，反向整理
```
novel-master 启动 → novel-master 探索收敛（将已有草稿转为设计文件）→ novel-review 审核 → novel-design 修复 → novel-write 续写
```

## 核心设计原则

### 1. 任意阶段切入
无需从第一步开始。用户已有世界观可直接进入角色设计；已有大纲可直接开始写作。Skill 会读取已有文件作为上下文。

### 2. 任意环节可重复迭代
- 构思报告可随时调整方向（novel-concept 报告迭代模式）
- 设计文件可随时局部修改（novel-design 迭代执行）
- 已写章节可无限次润色/重写（novel-write 迭代规则）
- 审核可无限次复验，不重复已确认结论（novel-review / novel-chapter-review / novel-complete-review 复验模式）

### 3. 修改影响可控
修改任何设计文件时，自动检查上下游关联文件的连锁影响，并生成影响报告供用户决策。

### 4. 用户主导
所有关键决策需用户确认：故事方向、候选方案、修复方案、探索收敛时机。

## 协作规则

- **novel-master** 是唯一写入 `project-status.md` 的 skill
- **novel-design** 是设计文件（`00-meta.md` ~ `05-index.md`）的唯一权威维护者
- **novel-write** 可更新 `05-index.md` 和 `02-characters.md` 中的「角色状态快照」，但不得修改 `04-outline.md` 的正式细纲
- **novel-review / novel-chapter-review / novel-complete-review** 只读不修改，通过对话交互发现问题

## 探索模式与收敛

当用户没有完整设计文件就想开始写作时：
1. `novel-write` 支持探索模式，边写边提取设计要素
2. 积累到一定量后，`novel-write` 自动提示用户启动收敛
3. `novel-master` 执行系统性探索收敛，将碎片整理为正式设计文件
4. 用户可用 `novel-design` 对收敛结果进行完善

---

> 📌 **入口建议**：新用户从 `novel-master` 启动，它会根据你的当前状态推荐下一步使用哪个 skill。
