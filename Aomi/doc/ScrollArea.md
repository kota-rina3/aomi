# ScrollArea — 滚动区域

`Aomi/ScrollArea.py` 提供 Deepin 风格滚动区域。

> 从本模块导入：`from Aomi.ScrollArea import AomiScrollArea`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiScrollArea` | `QScrollArea` | 滚动区域 |

---

## `AomiScrollArea`

Deepin 风格滚动区域，透明背景、无边框。

```python
scroll = AomiScrollArea()
scroll.setWidget(content_widget)
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**内置配置**：

- `setWidgetResizable(True)` — 内部控件可随视口调整大小。
- `setFrameShape(QFrame.Shape.NoFrame)` — 去掉边框。
- 透明背景、无边框样式。

用法沿用 `QScrollArea` 内建 API（`setWidget`、`setWidgetResizable` 等）。
