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
| **[novel-design](novel-design/SKILL.md)** | 世界观、角色、情节、大纲的系统性设计；**支持元数据变更后的世界观完全重写** | `00-meta.md` ~ `05-index.md` |
| **[novel-character](novel-character/SKILL.md)** | 角色创建、迭代、诊断、关系网、**声音指纹设计** | `02-characters.md` |
| **[novel-write](novel-write/SKILL.md)** | 章节写作、润色、探索写作、批量同步、**六维文学诊断** | `chapters/ch-XXX.md` |
| **[novel-review](novel-review/SKILL.md)** | 设计文件的逻辑自洽与结构质量审核 | `05-review.md` |
| **[novel-chapter-review](novel-chapter-review/SKILL.md)** | 单章/多章正文的写作质量审核 | `reviews/ch-XXX-review.md` |
| **[novel-complete-review](novel-complete-review/SKILL.md)** | 全书/分卷/中期里程碑的宏观审读与闭环检查 | `06-complete-review.md` |
| **[novel-fingerprint](novel-fingerprint/SKILL.md)** | 章节事实快照、跨章一致性对比、实体状态追踪 | `fingerprints/ch-XXX.fp` |

## Skill 触发速查

不知道该对哪个 skill 说什么？参考下表：

| 当你想说... | 触发 Skill | 示例 |
|-------------|-----------|------|
| "我想写小说" / "帮我启动项目" / "现在到哪了" / "下一步" | **novel-master** | "我想写一本悬疑小说，怎么开始？" |
| "帮我构思故事" / "不知道写什么" / "想个创意" | **novel-concept** | "帮我构思一个科幻背景的故事" |
| "设计世界观" / "设定背景" / "写设定" / "重新设计世界观" | **novel-design** | "按新的元数据重新生成世界观" |
| "写大纲" / "分章节" / "调整第三章大纲" | **novel-design** | "把第三章拆成两章" |
| "设计角色" / "人物设定" / "主角性格" / "深化反派" | **novel-character** | "给主角加上说话风格" |
| "写第 X 章" / "继续写" / "生成正文" / "写下一章" | **novel-write** | "写第五章" / "继续写" |
| "润色第三章" / "优化对话" / "调整节奏" / "感觉很枯燥" | **novel-write** | "第三章节奏太慢，调整一下" |
| "设定有没有矛盾" / "大纲有没有问题" / "审核设计文件" | **novel-review** | "检查一下世界观逻辑" |
| "看看这一章写得怎样" / "审阅第三章" / "这章有问题吗" | **novel-chapter-review** | "审核第五章的质量" |
| "全书审读" / "整体看看" / "结局怎么样" / "中期检查" | **novel-complete-review** | "审读第一卷" / "全书进度70%了，看看走向" |
| "生成第 5 章指纹" / "对比两章一致性" / "追踪某物品" | **novel-fingerprint** | "生成第3-5章指纹并对比" |

> 💡 **通用规则**：如果你不确定用哪个，直接对 **novel-master** 说你的需求，它会自动路由到正确的 skill。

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

## 核心设计原则

### 1. 任意阶段切入
无需从第一步开始。用户已有世界观可直接进入角色设计；已有大纲可直接开始写作；甚至已有草稿也可反向整理。Skill 会读取已有文件作为上下文。

### 2. 任意环节可重复迭代
- 构思报告可随时调整方向（novel-concept 报告迭代模式）
- 设计文件可随时局部修改，**元数据变更时支持完全重写**（novel-design 迭代执行 + 重新生成子流程）
- 已写章节可无限次润色/重写（novel-write 迭代规则）
- 审核可无限次复验，不重复已确认结论（novel-review / novel-chapter-review / novel-complete-review 复验模式）

### 3. 修改影响可控
修改任何设计文件时，自动检查上下游关联文件的连锁影响，并生成影响报告供用户决策。当用户**直接编辑文件**（不通过 skill）时，`novel-master` 状态扫描会检测到变更并主动提示连锁检查。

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

> 📌 **入口建议**：新用户从 `novel-master` 启动，它会根据你的当前状态推荐下一步使用哪个 skill。
