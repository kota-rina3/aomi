# ListWidget — 列表

`Aomi/ListWidget.py` 提供 Deepin 风格列表控件。

> 从本模块导入：`from Aomi.ListWidget import AomiListWidget`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiListWidget` | `QListWidget` | 列表 |

---

## `AomiListWidget`

Deepin 风格列表，圆角边框、条目 hover 浅灰、选中浅蓝。

```python
lst = AomiListWidget()
lst.addItems(["项目一", "项目二", "项目三"])
lst.itemClicked.connect(lambda item: print(item.text()))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**内置样式**：

- 背景主色、1px 边框、12px 圆角、4px 内边距。
- 条目 hover 时三级背景高亮。
- 条目选中时浅蓝背景（`rgba(0, 129, 255, 0.12)`）。

用法沿用 `QListWidget` 内建 API（`addItem`、`addItems`、`itemClicked`、`currentItemChanged` 等）。
