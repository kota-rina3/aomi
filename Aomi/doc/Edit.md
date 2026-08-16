# Edit — 文本 / 数值输入

`Aomi/Edit.py` 提供单行、多行、纯文本输入框，以及整数 / 浮点 / 日期 / 时间输入框。

> 从本模块导入：
> ```python
> from Aomi.Edit import (AomiLineEdit, AomiTextEdit, AomiPlainTextEdit,
>                        AomiSpinBox, AomiDoubleSpinBox, AomiTimeEdit,
>                        AomiDateEdit, AomiDateTimeEdit)
> ```

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiLineEdit` | `QLineEdit` | 单行输入框 |
| `AomiTextEdit` | `QTextEdit` | 多行文本编辑器（富文本） |
| `AomiPlainTextEdit` | `QPlainTextEdit` | 纯文本编辑器 |
| `AomiSpinBox` | `QSpinBox` | 整数输入框 |
| `AomiDoubleSpinBox` | `QDoubleSpinBox` | 浮点数输入框 |
| `AomiTimeEdit` | `QTimeEdit` | 时间输入框 |
| `AomiDateEdit` | `QDateEdit` | 日期输入框 |
| `AomiDateTimeEdit` | `QDateTimeEdit` | 日期时间输入框 |

---

## `AomiLineEdit`

Deepin 风格圆角单行输入框。

```python
edit = AomiLineEdit("请输入用户名")
edit.textChanged.connect(lambda t: print(t))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `placeholder` | `""` | 占位提示文字 |
| `parent` | `None` | 父控件 |

- 空闲态浅灰底，焦点时 2px 强调色边框，选中文字强调色背景。

---

## `AomiTextEdit`

Deepin 风格多行文本编辑器（富文本）。

```python
editor = AomiTextEdit(placeholder="请输入内容…")
editor.setPlainText("Hello Deepin")
print(editor.toPlainText())

editor.setReadOnly(True)
editor.textChanged.connect(lambda: print("内容已更改"))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `placeholder` | `""` | 占位提示文字（`QTextEdit` 原生无此功能，此处补齐） |
| `parent` | `None` | 父控件 |

- 焦点时强调色边框高亮，hover 背景微调。
- 只读模式自动切换为更浅背景。
- 内置横向 / 纵向滚动条样式。

---

## `AomiPlainTextEdit`

Deepin 风格纯文本编辑器。与 `AomiTextEdit` 差异：纯文本格式、无富文本开销，适合大文本 / 日志 / 代码；占位符为 Qt 原生支持。

```python
editor = AomiPlainTextEdit(placeholder="输入纯文本…")
editor.setPlainText("第 1 行\n第 2 行")
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `placeholder` | `""` | 占位提示文字 |
| `parent` | `None` | 父控件 |

---

## `AomiSpinBox`

Deepin 风格整数输入框 — 圆角背景 + 自绘 `+/−` 按钮 + 焦点高亮。

```python
spin = AomiSpinBox()
spin.setRange(0, 100)
spin.setValue(50)
spin.valueChanged.connect(lambda v: print(v))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

- 去掉系统默认三角形箭头，换成抗锯齿自绘 `+` / `−` 图标。
- hover 时按钮浅灰高亮、图标转强调色；pressed 时加深。
- 焦点时强调色边框，禁用自动变灰。

---

## `AomiDoubleSpinBox`

Deepin 风格浮点数输入框，视觉与 `AomiSpinBox` 一致，支持小数与步长。

```python
spin = AomiDoubleSpinBox()
spin.setRange(0.0, 1.0)
spin.setSingleStep(0.1)
spin.setDecimals(2)
spin.valueChanged.connect(lambda v: print(v))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

---

## `AomiTimeEdit`

Deepin 风格时间输入框 — 圆角背景 + 自绘 `+/−` 按钮。

```python
from PyQt6.QtCore import QTime
time = AomiTimeEdit()
time.setTime(QTime(14, 30))
time.timeChanged.connect(lambda t: print(t.toString()))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

---

## `AomiDateEdit`

Deepin 风格日期输入框 — 圆角背景 + 自绘 `+/−` 按钮 + 日历下拉按钮。

```python
from PyQt6.QtCore import QDate
date = AomiDateEdit()
date.setDate(QDate.currentDate())
date.dateChanged.connect(lambda d: print(d.toString()))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

---

## `AomiDateTimeEdit`

Deepin 风格日期时间输入框 — 圆角背景 + 自绘 `+/−` 按钮 + 日历下拉按钮。

```python
from PyQt6.QtCore import QDateTime
dt = AomiDateTimeEdit()
dt.setDateTime(QDateTime.currentDateTime())
dt.dateTimeChanged.connect(lambda d: print(d.toString()))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

> 日期 / 时间类输入框额外美化日历下拉按钮，当前编辑分段高亮为强调色。
