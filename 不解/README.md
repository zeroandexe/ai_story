# 小说工厂 - 小说创作 Skill 套件

一套模块化、可迭代的小说创作辅助技能，覆盖从灵感构思到全书审读的完整创作流程。

> ⚠️ **重要：所有创作指令必须以「小说工厂」开头**，例如"小说工厂，写大纲"。未带关键字时，AI 不会激活 skill 系统，仅按普通方式处理请求。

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
                              │
                              ▼
                       ┌──────────┐
                       │ 事实指纹  │
                       │ novel-   │
                       │ fingerprint│
                       └──────────┘
```

## 9 个 Skill 的职责

| Skill | 核心职责 | 产出文件 |
|-------|---------|---------|
| **[novel-master](novel-master/SKILL.md)** | 项目协调、状态看板、阶段路由、探索收敛、文件变更检测 | `project-status.md` |
| **[novel-concept](novel-concept/SKILL.md)** | 故事构思、DNA检测问卷、灵感收敛 | `00-concept-report.md` |
| **[novel-design](novel-design/SKILL.md)** | 世界观、角色、情节、大纲的系统性设计；**支持元数据变更后的世界观完全重写**；**支持 `03-events.md` 内部段落同步（根据事件链自动重写对话预设计、场景预演和逻辑检查）** | `00-meta.md` ~ `05-index.md` |
| **[novel-character](novel-character/SKILL.md)** | 角色创建、迭代、诊断、关系网、**声音指纹设计** | `02-characters.md` |
| **[novel-write](novel-write/SKILL.md)** | 章节写作、润色、探索写作、批量同步、**六维文学诊断** | `chapters/ch-XXX.md` |
| **[novel-review](novel-review/SKILL.md)** | 设计文件的逻辑自洽与结构质量审核 | `05-review.md` |
| **[novel-chapter-review](novel-chapter-review/SKILL.md)** | 单章/多章正文的写作质量审核 | `reviews/ch-XXX-review.md` |
| **[novel-complete-review](novel-complete-review/SKILL.md)** | 全书/分卷/中期里程碑的宏观审读与闭环检查 | `06-complete-review.md` |
| **[novel-fingerprint](novel-fingerprint/SKILL.md)** | 章节事实快照、跨章一致性对比、实体状态追踪 | `fingerprints/ch-XXX.fp` |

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
| `chapters/ch-XXX.md` | "小说工厂，写第X章" / "小说工厂，继续写" / "小说工厂，生成正文" | **novel-write** |
| `05-review.md` | "小说工厂，审核设计" / "小说工厂，设定有没有矛盾" / "小说工厂，大纲有没有问题" | **novel-review** |
| `06-complete-review.md` | "小说工厂，全书审读" / "小说工厂，整体看看" / "小说工厂，中期检查" | **novel-complete-review** |
| `reviews/ch-XXX-review.md` | "小说工厂，审阅第X章" / "小说工厂，看看这一章写得怎样" | **novel-chapter-review** |
| `fingerprints/ch-XXX.fp` | "小说工厂，生成第X章指纹" / "小说工厂，分析指纹" / "小说工厂，对比两章一致性" | **novel-fingerprint** |
| `92-preferences.md` | "小说工厂，记录偏好" / "小说工厂，学习我的风格" | **novel-write** (可选) |
| `archive/` | 重构时自动迁移（无需口令） | **novel-design** |

> 💡 **通用规则**：如果你不确定用哪个，说"**小说工厂**，现在到哪了"，**novel-master** 会扫描项目状态并推荐下一步。

## 文件体系

创作过程中会生成以下文件：

```
project-status.md      # 项目全局状态看板（novel-master 维护）
00-concept-report.md   # 故事种子报告（novel-concept）
00-meta.md             # 项目元数据（novel-design）
00-idea.md             # 灵感碎片/探索素材（novel-write 探索模式 / novel-master 收敛）
01-world.md            # 世界观设定（novel-design）
02-characters.md       # 角色设定（novel-character / novel-design）
03-events.md           # 重点事件链（novel-design）
04-outline.md          # 章节细纲（novel-design）
04b-threads.md         # 线索追踪表（novel-design，可选）
05-index.md            # 章节内容索引（novel-design 建框架，novel-write 更新）
05-review.md           # 设计审核报告（novel-review）
06-complete-review.md  # 全书审读报告（novel-complete-review）
chapters/
  ch-001.md            # 章节正文（novel-write）
  ch-002.md
fingerprints/
  ch-001.fp            # 章节事实指纹（novel-fingerprint）
  ch-002.fp
reviews/
  ch-001-review.md     # 章节审核记录（novel-chapter-review，可选）
archive/               # 废弃版本备份（重构时自动迁移）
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

### 路径 E：元数据变更，世界重构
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
- 已写章节可无限次润色/重写（novel-write 迭代规则）
- 审核可无限次复验，不重复已确认结论（novel-review / novel-chapter-review / novel-complete-review 复验模式）

### 3. 修改影响可控
修改任何设计文件时，自动检查上下游关联文件的连锁影响，并生成影响报告供用户决策。当用户**直接编辑文件**（不通过 skill）时，`novel-master` 状态扫描会检测到变更并主动提示连锁检查。

**`03-events.md` 特殊规则**：该文件内部采用"事件链（三）→ 对话预设计（四）→ 场景预演（五）→ 逻辑检查（六）"的依赖结构。修改"三"后，skill 会自动扫描并提示同步下游段落，支持**重写**而非局部修补，且"三"的内容始终保持不变。

### 4. 跨章一致性保障
`novel-fingerprint` 为每章生成结构化事实快照（角色状态、物品位置、线索释放）。正式写作模式下，novel-write **默认**在完成每章后更新指纹，为重构和审核提供事实锚点。

### 5. 用户主导
所有关键决策需用户确认：故事方向、候选方案、修复方案、探索收敛时机、世界观重构差异报告。

## 协作规则

- **novel-master** 是唯一写入 `project-status.md` 的 skill，负责检测文件变更并提示连锁影响
- **novel-design** 是设计文件（`00-meta.md` ~ `05-index.md`）的唯一权威维护者，**支持元数据变更后的世界观完全重写**
- **novel-character** 负责角色**个体**的声音指纹设计，写入 `02-characters.md`；`novel-write` 负责**通用对话规则**和按设计执行
- **novel-write** 可更新 `05-index.md` 和 `02-characters.md` 中的「角色状态快照」，但不得修改角色基础设定和 `04-outline.md` 的正式细纲
- **novel-write** 探索模式的产出为**临时草案**（对话中展示），正式整合由 `novel-master` 探索收敛统一处理
- **novel-review / novel-chapter-review / novel-complete-review** 只读不修改，通过对话交互发现问题
- **novel-fingerprint** 生成并维护指纹文件，其他 skill **只读不写**

## 探索模式与收敛

当用户没有完整设计文件就想开始写作时：
1. `novel-write` 支持探索模式，边写边提取**临时设计草案**（不直接覆盖正式设计文件）
2. 积累到一定量后，`novel-write` 提示用户启动收敛
3. `novel-master` 执行系统性探索收敛，扫描全部探索章节和 `00-idea.md`，将碎片整理为正式设计文件
4. 用户可用 `novel-design` 对收敛结果进行完善，然后进入正式写作

---

> 📌 **入口建议**：新用户先说"**小说工厂**，现在到哪了"，**novel-master** 会扫描项目状态并推荐下一步使用哪个 skill。
