# ProgressBar — 进度条

`Aomi/ProgressBar.py` 提供 Deepin 风格进度条。

> 从本模块导入：`from Aomi.ProgressBar import AomiProgressBar`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiProgressBar` | `QProgressBar` | 进度条 |

---

## `AomiProgressBar`

Deepin 风格进度条，隐藏文字、固定高度、渐变填充。

```python
bar = AomiProgressBar()
bar.setRange(0, 100)
bar.setValue(50)
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**内置配置**：

- 隐藏进度文字（`setTextVisible(False)`）。
- 固定高度 `20` px。
- 轨道为浅灰圆角，填充块为 `#66C2FF → #0081FF` 水平渐变圆角。

用法沿用 `QProgressBar` 内建 API（`setRange`、`setValue`、`valueChanged` 信号等）。
