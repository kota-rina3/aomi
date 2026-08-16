# Button — 按钮类控件

`Aomi/Button.py` 提供按钮、单选 / 复选按钮、开关与旋钮等按钮类控件。

> 从本模块导入：`from Aomi.Button import AomiPushButton, AomiRadioButton, AomiCheckBox, AomiSwitchButton, AomiDial`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiPushButton` | `QPushButton` | 圆角按钮 |
| `AomiRadioButton` | `QRadioButton` | 单选按钮 |
| `AomiCheckBox` | `QCheckBox` | 复选按钮 |
| `AomiSwitchButton` | `QCheckBox` | 开关控件（自绘） |
| `AomiDial` | `QDial` | 旋钮（完全自绘） |

---

## `AomiPushButton`

Deepin 风格圆角按钮，渐变色背景，键盘焦点时显示强调色边框。

```python
btn = AomiPushButton("确定")
btn.clicked.connect(on_clicked)
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `text` | `"我是按钮"` | 按钮文字 |
| `parent` | `None` | 父控件 |

**交互态**：`hover` 背景加深、`pressed` 背景转为蓝灰并文字变强调色、键盘焦点（Tab/Backtab/快捷键）显示 2px 强调色边框。

---

## `AomiRadioButton`

Deepin 风格单选按钮，选中时显示强调色描边圆点。

```python
r1 = AomiRadioButton("选项 A")
r2 = AomiRadioButton("选项 B")
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `text` | `"选择1"` | 文字 |
| `parent` | `None` | 父控件 |

---

## `AomiCheckBox`

Deepin 风格复选按钮，选中时显示强调色圆角方块 + 白色对勾（对勾为运行时生成的抗锯齿 PNG）。

```python
cb = AomiCheckBox("启用该功能")
cb.toggled.connect(lambda on: print(on))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `text` | `"选择1"` | 文字 |
| `parent` | `None` | 父控件 |

---

## `AomiSwitchButton`

Deepin 风格开关控件，完全自绘轨道 + 圆角手柄。

```python
switch = AomiSwitchButton()
switch.toggled.connect(lambda on: print("Switch:", on))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

- 固定尺寸 `44 × 24`，鼠标指针为手型。
- 继承 `QCheckBox`，通过 `isChecked()` / `setChecked()` 与 `toggled` 信号交互。
- 点击（左键）即可切换状态。

---

## `AomiDial`

Deepin 风格旋钮，完全自绘：圆角表盘 + 轨道弧 + 已填充弧 + 手柄指示点。

```python
dial = AomiDial()
dial.setRange(0, 100)
dial.setValue(42)
dial.valueChanged.connect(lambda v: print(v))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**特性**：

- 最小值位于左下方（7:30 方向），最大值位于右下方（4:30 方向），弧线沿顶部扫过，底部留 90° 缺口（与 Qt 默认 `QDial` 视觉一致）。
- `setWrapping(True)` 时弧线闭合为整圈。
- `setNotchesVisible(True)` 时沿弧线外侧绘制刻度，间距由 `notchTarget()` 控制。
- 值、范围、步进、键盘 / 鼠标交互均沿用 `QDial` 内建行为。
- 禁用时颜色自动淡化为灰。

### 尺寸提示

- `sizeHint()` / `minimumSizeHint()` 均为 `44 × 44`。
