---
type: style-index
last_updated: "2026-06-13"
total_styles: 2
---

# 风格画像索引

本索引记录项目已学习的叙事工艺风格。每个风格都是一份**工艺手册**，供 `novel-chapter-write` 在按细纲写作时调用。

---

## 全局说明

- 风格画像只包含抽象的叙事工艺策略，不包含任何情节、角色姓名、地名或原文引用。
- 风格画像不保存任何统计指标（如平均句长、对话占比等），只提供可执行的写作指令。
- 调用风格时，`novel-chapter-write` 应优先遵循画像中的「写作约束」与「核心工艺策略」。

---

## 风格列表

| 风格标签 | 中文名 | 一句话定义 | 来源 |
|---------|--------|-----------|------|
| `pingheng-ganzhi` | 平衡感知 | 第三人称限知、感知优先的日常悬疑风格，以克制留白释放情绪，通过环境细节与对话碎片缓慢铺设信息。 | `chapters-story/ch-001.md` |
| `chenwen-zhishi` | 沉稳智识 | 对话主导、信息逐层释放的沉稳智识风格，以问答结构推进叙事，情绪克制，空间服务于权力关系与对话张力。 | `C:\Users\zeroa\Downloads\银河帝国1-基地-08.txt` |

---

## 按场景快速查找

| 场景需求 | 推荐风格 |
|---------|---------|
| 日常悬疑开场 / 氛围铺垫 | `pingheng-ganzhi` |
| 异常缓慢侵入现实 | `pingheng-ganzhi` |
| 导师向学生揭示计划 | `chenwen-zhishi` |
| 复杂设定的信息交付 | `chenwen-zhishi` |
| 政治博弈对话 | `chenwen-zhishi` |
| 感知 + 信息交付组合 | `pingheng-ganzhi` + `chenwen-zhishi` |

---

## 使用方式

在调用 `novel-chapter-write` 时指定风格：

```
小说工厂，按 pingheng-ganzhi 风格写第 X 章
```

或在风格试写任务中使用：

```
小说工厂，按照 pingheng-ganzhi 风格写一个例子
小说工厂，按照 chenwen-zhishi 风格仿写 chapters-story/ch-002.md
```

---

## 维护规则

- 新增风格：由 `novel-style-analyzer` 在学习新参考文本后自动写入。
- 删除风格：手动删除对应 `{style-tag}.md` 文件，并同步更新本索引。
- 修改风格：更新对应 `{style-tag}.md` 文件后，同步更新本索引中的「一句话定义」。
