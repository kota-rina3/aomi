# Slider — 滑块

`Aomi/Slider.py` 提供 Deepin 风格自绘滑块。

> 从本模块导入：`from Aomi.Slider import AomiSlider`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiSlider` | `QSlider` | 滑块（自绘） |

---

## `AomiSlider`

Deepin 风格滑块 — 自绘轨道 + 圆角矩形手柄。

```python
slider = AomiSlider(Qt.Orientation.Horizontal)
slider.setRange(0, 100)
slider.setValue(50)
slider.valueChanged.connect(lambda v: print(v))

# 虚线样式
slider.setDashPattern(5, 3)
# 刻度
slider.setTickInterval(10)
slider.setTickPosition(QSlider.TickPosition.TicksBelow)
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `orientation` | `Qt.Orientation.Horizontal` | 方向（水平 / 垂直） |
| `parent` | `None` | 父控件 |

**特性**：

- 参考 DTK DSlider 设计：实线轨道（可切虚线）、圆角矩形手柄、disabled 自动变灰。
- 支持水平 / 垂直方向、刻度标记、键盘焦点。
- 鼠标点击轨道 / 拖动手柄均可直接跳转值。
- 键盘方向键步进，支持 `PageUp` / `PageDown` 大步长、`Home` / `End` 跳转两端。

### 公开配置 API

| 方法 | 说明 |
| --- | --- |
| `setTrackWidth(w)` / `trackWidth()` | 轨道矩形宽度（px），`0` 或负数 = 自动填满。水平控制长度，垂直控制粗细 |
| `setTrackHeight(h)` / `trackHeight()` | 轨道矩形高度（px），默认 `4` |
| `setDashPattern(length, gap)` | 虚线样式；任一参数 `≤0` 恢复实线 |
| `dashLength()` / `dashGap()` | 返回虚线参数 |
| `setHandleSizes(normal, hover=0, pressed=0)` | 手柄尺寸（px），最小 6；`hover`/`pressed` 参数保留兼容但已无效 |
| `handleSize()` | 返回手柄尺寸（默认 `24`） |

### 尺寸提示

- `sizeHint()`：水平默认 `200 × 32`，垂直默认 `32 × 200`。
- `minimumSizeHint()` 依据手柄尺寸与轨道厚度计算。
