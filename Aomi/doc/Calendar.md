# Calendar — 日历

`Aomi/Calendar.py` 提供 Deepin 风格日历控件。

> 从本模块导入：`from Aomi.Calendar import AomiCalendar`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiCalendar` | `QCalendarWidget` | 日历 |

---

## `AomiCalendar`

Deepin 风格日历控件，圆角导航栏、网格线与强调色选中态。

```python
cal = AomiCalendar()
cal.selectionChanged.connect(lambda: print(cal.selectedDate().toString()))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**内置配置**：

- 显示网格线（`setGridVisible(True)`）。
- 每周第一天为周日（`Qt.DayOfWeek.Sunday`）。
- 默认尺寸 `400 × 400`。
- 导航栏圆角、月份 / 年份按钮透明背景，hover 浅灰高亮。
- 选中日期使用强调色背景 + 白字 + 2px 强调色外框。

用法沿用 `QCalendarWidget` 全部内建 API（`selectedDate()`、`setDateRange()`、`selectionChanged` 信号等）。
