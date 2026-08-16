# Aomi UI for PyQt6

蓝海UI，是参考 DTK（deepin Tool Kit）设计规范，为 PyQt6 应用开发提供 deepin 风格控件的 UI 库。

## 展示（Linux + Windows）

<img width="1366" height="768" alt="aomi1" src="https://github.com/user-attachments/assets/822370dd-d778-45e2-8a98-9857c8dc46ea" />

<img width="1366" height="768" alt="屏幕截图(527)" src="https://github.com/user-attachments/assets/f432c3a4-8ff7-4aeb-b9b5-16fa7a771d9a" />

## 特点

- 圆角、柔和阴影、抗锯齿自绘控件
- 键盘焦点高亮与无障碍交互
- 仅基于 PyQt6，不引入其他模块
- 支持Windows、macOS和Linux

## 导入方式

包名为 `Aomi`，各控件位于对应模块中：

```python
from Aomi.Color import Colors, AomiTheme, make_shadow
from Aomi.Button import AomiPushButton
from Aomi.MainWindow import AomiWindow
```

## 示例

执行`python3 example.py`即可看到目前适配的控件。

## 控件索引

| 模块 | 控件 | 基类 | 说明 |
| --- | --- | --- | --- |
| [Color](/Aomi/doc/Color.md) | `Colors` | — | 设计规范颜色令牌 |
| | `AomiTheme` | `QObject` | 主题管理器 |
| | `make_shadow()` | — | 阴影效果工厂函数 |
| [Button](/Aomi/doc/Button.md) | `AomiPushButton` | `QPushButton` | 圆角按钮 |
| | `AomiRadioButton` | `QRadioButton` | 单选按钮 |
| | `AomiCheckBox` | `QCheckBox` | 复选按钮 |
| | `AomiSwitchButton` | `QCheckBox` | 开关控件（自绘） |
| | `AomiDial` | `QDial` | 旋钮（完全自绘） |
| [Calendar](/Aomi/doc/Calendar.md) | `AomiCalendar` | `QCalendarWidget` | 日历 |
| [Card](/Aomi/doc/Card.md) | `AomiCard` | `QWidget` | 圆角卡片容器 |
| [ComboBox](/Aomi/doc/ComboBox.md) | `AomiComboBox` | `QComboBox` | 下拉选择框 |
| | `AomiFontCombo` | `QFontComboBox` | 字体选择框 |
| [Dialog](/Aomi/doc/Dialog.md) | `AomiPrivacyDialog` | `QDialog` | 隐私条款对话框 |
| [Edit](/Aomi/doc/Edit.md) | `AomiLineEdit` | `QLineEdit` | 单行输入框 |
| | `AomiTextEdit` | `QTextEdit` | 多行文本编辑器 |
| | `AomiPlainTextEdit` | `QPlainTextEdit` | 纯文本编辑器 |
| | `AomiSpinBox` | `QSpinBox` | 整数输入框 |
| | `AomiDoubleSpinBox` | `QDoubleSpinBox` | 浮点数输入框 |
| | `AomiTimeEdit` | `QTimeEdit` | 时间输入框 |
| | `AomiDateEdit` | `QDateEdit` | 日期输入框 |
| | `AomiDateTimeEdit` | `QDateTimeEdit` | 日期时间输入框 |
| [Lcd](/Aomi/doc/Lcd.md) | `AomiLCD` | `QLCDNumber` | 数码管显示 |
| [ListWidget](/Aomi/doc/ListWidget.md) | `AomiListWidget` | `QListWidget` | 列表 |
| [MainWindow](/Aomi/doc/MainWindow.md) | `AomiWindow` | `QMainWindow` | 无边框圆角窗口 |
| [Menu](/Aomi/doc/Menu.md) | `AomiMenu` | `QMenu` | 右键菜单 |
| [Notice](/Aomi/doc/Notice.md) | `AomiToast` | `QWidget` | 浮层通知提示 |
| [ProgressBar](/Aomi/doc/ProgressBar.md) | `AomiProgressBar` | `QProgressBar` | 进度条 |
| [ScrollArea](/Aomi/doc/ScrollArea.md) | `AomiScrollArea` | `QScrollArea` | 滚动区域 |
| [Slider](/Aomi/doc/Slider.md) | `AomiSlider` | `QSlider` | 滑块（自绘） |

## TODO

- 适配更多控件
- 支持深色模式
- 细节优化
- 鸿蒙适配

## 贡献

欢迎提交 PR！若想贡献代码，请先fork并在自己的分支上更改，测试通过后再提交 PR。
本项目允许 AI 生成的代码，需确保代码质量并通过本地测试，以保证项目的稳定性。

## 许可证

本项目遵循 [GPLv3](/LICENSE) 许可证。
