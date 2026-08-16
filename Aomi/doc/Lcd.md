# Lcd — 数码管显示

`Aomi/Lcd.py` 提供 Deepin 风格数码管显示控件。

> 从本模块导入：`from Aomi.Lcd import AomiLCD`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiLCD` | `QLCDNumber` | 数码管显示 |

---

## `AomiLCD`

Deepin 风格数码管显示，扁平段样式 + 浅灰描边。

```python
lcd = AomiLCD()
lcd.display(42)
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**内置配置**：

- 段样式为 `QLCDNumber.SegmentStyle.Flat`。
- 文字颜色 `#4B4B4B`，边框 `1.5px solid #E3E3E3`。

用法沿用 `QLCDNumber` 内建 API（`display()`、`setDigitCount()` 等）。
