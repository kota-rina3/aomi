# Menu — 右键菜单

`Aomi/Menu.py` 提供 Deepin 风格右键菜单。

> 从本模块导入：`from Aomi.Menu import AomiMenu`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiMenu` | `QMenu` | 右键菜单 |

---

## `AomiMenu`

Deepin 风格右键菜单 — 圆角 + 柔和阴影 + 图标 + 快捷键 + 亮暗主题自适应。

```python
from PyQt6.QtGui import QIcon, QCursor

menu = AomiMenu(parent)
menu.addAction("打开")
menu.addAction("保存")

action = menu.add_menu_action("复制", icon=QIcon("copy.svg"), shortcut="Ctrl+C")

menu.addSeparator()
menu.exec(QCursor.pos())
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**特性**：

- 单窗口 translucent 方案：阴影画在窗口自身 padding 边距内，避免透明窗口合成失效露出黑边。
- 自动跟随 `AomiTheme` 切换亮 / 暗样式。
- 原生支持 `QIcon` 图标与 `QKeySequence` 快捷键。
- 子菜单（`addMenu`）递归继承全部特性。
- Windows 下不支持半透明背景，自动回退为「无阴影 + mask 圆角」；Linux / macOS 走 translucent 阴影。

### 方法

| 方法 | 说明 |
| --- | --- |
| `add_menu_action(text, *, icon=None, shortcut=None, checkable=False, enabled=True, slot=None) -> QAction` | 一站式创建菜单项 |
| `addMenu(title) -> AomiMenu` | 创建子菜单（自动使用 `AomiMenu` 样式） |

#### `add_menu_action` 参数

| 参数 | 说明 |
| --- | --- |
| `text` | 菜单文字 |
| `icon` | 可选图标（`QIcon` 或路径字符串） |
| `shortcut` | 快捷键字符串，如 `"Ctrl+C"`、`"Shift+Del"` |
| `checkable` | 是否为勾选项（显示 ✔ 标记） |
| `enabled` | 是否可点击 |
| `slot` | 触发时的回调（也可事后通过 `action.triggered.connect()` 绑定） |
