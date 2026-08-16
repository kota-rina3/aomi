# Color — 主题与颜色

`Aomi/Color.py` 提供设计规范颜色令牌、亮 / 暗主题枚举、主题管理器与阴影工厂函数，是全部控件样式的基础。

> 从本模块导入：`from Aomi.Color import Colors, AomiTheme, Theme, make_shadow`

## 控件列表

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| `Colors` | 类 | Deepin 设计规范颜色令牌（亮色 + 暗色） |
| `Theme` | `Enum` | 亮 / 暗主题枚举 |
| `AomiTheme` | `QObject` | 主题管理器（QSS 加载与切换） |
| `make_shadow()` | 函数 | 创建 `QGraphicsDropShadowEffect` |

---

## `Colors`

颜色令牌类，所有颜色以大写常量形式暴露。

### 亮色主题令牌

| 令牌 | 值 | 用途 |
| --- | --- | --- |
| `BG_PRIMARY` | `#FFFFFF` | 主背景 |
| `BG_SECONDARY` | `#F8F8F8` | 次背景 |
| `BG_TERTIARY` | `#F0F0F0` | 三级背景 |
| `BG_HOVER` | `#E8E8E8` | 悬停背景 |
| `BG_PRESSED` | `#DADADA` | 按下背景 |
| `BG_SELECTED` | `#0081FF` | 选中背景 |
| `FG_PRIMARY` | `#1A1A1A` | 主前景（文字） |
| `FG_SECONDARY` | `#555555` | 次前景 |
| `FG_DISABLED` | `#BBBBBB` | 禁用前景 |
| `TEXT` | `#4D4D4D` | 正文文字 |
| `ACCENT` | `#0081FF` | 强调色 |
| `ACCENT_HOVER` | `#2495FF` | 强调色悬停 |
| `ACCENT_PRESSED` | `#006DD4` | 强调色按下 |
| `BORDER` | `#E0E0E0` | 边框 |
| `BORDER_FOCUS` | `#0081FF` | 焦点边框 |
| `BUTTON_BORDER` | `#DBDBDB` | 按钮边框 |
| `IDLE` | `#E5E5E5` | 空闲态（输入框底） |
| `SHADOW` | `rgba(0,0,0,0.08)` | 阴影 |
| `WARNING` | `#FF6D00` | 警告 |
| `DANGER` | `#FF3B30` | 危险 |
| `SUCCESS` | `#34C759` | 成功 |
| `TITLEBAR_BG` | `#FFFFFF` | 标题栏背景 |
| `SCROLLBAR_BG` | `#808080` | 滚动条 |
| `SCROLLBAR_HOVER` | `#4C4C4C` | 滚动条悬停 |

### 暗色主题

```python
dark = Colors.dark()  # dict[str, str]
```

`Colors.dark()` 返回暗色主题令牌字典，覆盖亮色中绝大部分令牌（`BG_SELECTED`、`ACCENT`、`WARNING` 等保持不变）。

---

## `Theme`

```python
class Theme(Enum):
    LIGHT = "light"
    DARK  = "dark"
```

---

## `AomiTheme`

主题管理器：加载 QSS 样式并支持亮色 / 暗色切换。

### 类方法

| 方法 | 说明 |
| --- | --- |
| `load(app, theme=Theme.LIGHT, qss_path="") -> AomiTheme` | 加载并应用主题（单例）。`qss_path` 为空时在同目录查找 `aomi.qss` |
| `instance() -> AomiTheme | None` | 返回当前主题实例（未加载返回 `None`） |

### 属性

| 属性 | 说明 |
| --- | --- |
| `current_theme -> Theme` | 当前主题枚举 |

### 实例方法

| 方法 | 说明 |
| --- | --- |
| `apply_theme(theme)` | 应用指定主题（重新读取 QSS，暗色时做颜色替换） |
| `toggle()` | 在亮 / 暗之间切换 |
| `set_light()` | 切换为亮色 |
| `set_dark()` | 切换为暗色 |

### 信号

| 信号 | 说明 |
| --- | --- |
| `themeChanged(str)` | 主题切换时发出，参数为 `"light"` / `"dark"` |

### 示例

```python
theme = AomiTheme.load(app, Theme.LIGHT)
theme.toggle()                 # 切换到暗色
theme.themeChanged.connect(lambda name: print("theme:", name))
```

---

## `make_shadow()`

```python
def make_shadow(blur_radius=60, offset=(0, 10), color=QColor(0, 0, 0, 50)) -> QGraphicsDropShadowEffect
```

创建 `QGraphicsDropShadowEffect` 阴影效果。

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `blur_radius` | `60` | 模糊半径 |
| `offset` | `(0, 10)` | 偏移量 `(x, y)` |
| `color` | `QColor(0,0,0,50)` | 阴影颜色 |

```python
effect = make_shadow(20, (0, 0), QColor(0, 0, 0, 30))
widget.setGraphicsEffect(effect)
```
