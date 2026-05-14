# 小说工厂 - 项目指引

本项目是一个使用结构化小说创作流程的"小说工厂"。项目包含多个专门的创作 skill，用于协调从构思到完稿的完整工作流。

## 核心规则：Skill 触发关键字

**只有当用户输入中包含关键字「小说工厂」时，才激活本项目的小说创作 skill 系统。**

- ✅ 用户说"**小说工厂**，写大纲" → **激活 skill 系统**，按下方规则执行
- ✅ 用户说"用**小说工厂**设计角色" → **激活 skill 系统**，按下方规则执行
- ❌ 用户说"写大纲"（无关键字） → **不激活 skill**，将 `novel-*/SKILL.md` 视为普通参考文档，按通用方式处理
- ❌ 用户说"帮我看看这个项目"（无关键字） → **不激活 skill**，按通用项目分析处理

## Skill 激活后的执行流程

一旦检测到「小说工厂」关键字，按以下顺序执行：

### 第一步：读取 novel-master
**必须首先读取 `novel-master/SKILL.md`**，执行其规范中的工作流程：
1. **状态扫描**（模式 B）：扫描目录，判断当前项目所处阶段
2. **意图路由**（模式 C）：根据用户具体需求，路由到对应的子 skill
3. **阶段过渡引导**（模式 D）：如用户完成某阶段后询问下一步，给出明确建议

### 第二步：按 novel-master 路由执行子 skill
根据 `novel-master/SKILL.md` 的模式 C 意图路由表，将用户请求映射到对应子 skill：

| 用户说法示例 | 目标 Skill | 说明 |
|-------------|-----------|------|
| "构思故事" / "想个创意" | **novel-concept** | 故事构思阶段 |
| "设计世界观" / "设定背景" | **novel-design** P2/P1 | 框架/世界观设计 |
| "设计角色" / "人物设定" | **novel-character** | 角色设计 |
| "写大纲" / "分章节" / "情节安排" | **novel-design** P4/P5 | 情节/章节规划 |
| "写第 X 章" / "继续写" / "生成正文" | **novel-write** | 正文写作 |
| "审阅章节" | **novel-chapter-review** | 章节级审核 |
| "设定有没有矛盾" / "大纲有没有问题" | **novel-review** | 设计文件审核 |
| "全书审读" / "整体看看" | **novel-complete-review** | 全书级审读 |
| "修改设定" / "调整大纲" / "修复设定" | **novel-design** 修复模式 | 定向修复 |
| "现在到哪了" / "下一步" | **novel-master** 模式 B | 状态扫描 |

### 第三步：读取对应子 skill 并执行
路由确定后，**读取对应子 skill 的 `SKILL.md`**，严格按照其规范执行任务，包括：
- 前置条件检查
- 文件读取顺序
- 输出格式规范
- 迭代规则

## Skill 清单

| Skill | 路径 | 职责 |
|-------|------|------|
| novel-master | `novel-master/SKILL.md` | 项目协调、状态扫描、意图路由、阶段过渡 |
| novel-concept | `novel-concept/SKILL.md` | 故事构思与灵感收敛 |
| novel-design | `novel-design/SKILL.md` | 世界观/角色/情节/大纲设计、修复模式 |
| novel-character | `novel-character/SKILL.md` | 角色专门设计、迭代与诊断 |
| novel-write | `novel-write/SKILL.md` | 正文生成、润色、修改 |
| novel-review | `novel-review/SKILL.md` | 设计文件独立审核 |
| novel-complete-review | `novel-complete-review/SKILL.md` | 全书级审读 |
| novel-chapter-review | `novel-chapter-review/SKILL.md` | 单章审核 |
| novel-fingerprint | `novel-fingerprint/SKILL.md` | 章节指纹提取与事实追踪 |

## 项目文件结构

```
00-meta.md              # 项目元数据（题材、风格、篇幅、约束）
01-world.md             # 世界观与故事背景
02-characters.md        # 角色设定
03-events.md            # 重点事件与情节链
04-outline.md           # 章节划分与细纲（由 novel-design 生成）
04b-threads.md          # [可选] 线索与伏笔追踪表
05-index.md             # 章节内容索引
chapters/               # 正文章节（由 novel-write 生成）
fingerprints/           # 章节指纹（由 novel-fingerprint 生成）
reviews/                # 审核记录（由 novel-review / novel-chapter-review 生成）
project-status.md       # 项目全局状态看板（由 novel-master 维护）
```

## 注意事项

1. **关键字唯一性**：「小说工厂」是本项目的唯一触发关键字。不要通过其他关键词（如"写小说""设计故事"等）推断用户意图。
2. **skill 不自动激活**：即使对话上下文明显与小说创作相关（如用户之前讨论过角色设定），如果当前输入中没有「小说工厂」关键字，仍不自动激活 skill。
3. **novel-master 的必要性**：`novel-master` 是 skill 系统的入口，负责状态扫描和路由。激活 skill 后，**必须先读取 `novel-master/SKILL.md`**，不能直接跳转到子 skill。
4. **只读不写边界**：各 skill 对项目文件的读写权限不同（如 `novel-review` 只读不写），执行时必须遵守对应 skill 的核心原则。
