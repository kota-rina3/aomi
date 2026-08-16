# MainWindow — 窗口

`Aomi/MainWindow.py` 提供无边框圆角窗口。

> 从本模块导入：`from Aomi.MainWindow import AomiWindow`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiWindow` | `QMainWindow` | 无边框圆角窗口 |

---

## `AomiWindow`

Deepin 风格无边框窗口，带圆角和阴影，支持拖动。

```python
window = AomiWindow()
window.setWindowTitle("My App")
window.setWindowSize(900, 640)   # 内容区大小，阴影边距自动外扩
window.show()
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父窗口 |

**实现结构**：`QMainWindow`（无边框 + 透明背景）→ 外层容器（四周留阴影边距）→ 内容容器（绘制圆角背景 + 承载阴影）。往窗口中添加内容时，推荐使用公开接口，无需访问私有属性：

```python
window = AomiWindow()
window.setWindowSize(900, 640)
window.addWidget(AomiPushButton("确定"))   # 直接添加控件
window.addWidget(AomiPushButton("取消"))
```

### 内容区

| 方法 | 说明 |
| --- | --- |
| `addWidget(widget, stretch=0, alignment=None)` | 向内容区添加控件，无需手动获取容器 |
| `addLayout(layout, stretch=0)` | 向内容区添加布局 |

| 属性 | 说明 |
| --- | --- |
| `content` | 内容区容器（`QWidget`），可直接访问 `window.content` 用于自定义布局 |

### 尺寸 / 透明 / 拖动

| 方法 | 说明 |
| --- | --- |
| `setWindowSize(w, h)` | 设置内容区尺寸；窗口整体向外扩出阴影边距 |
| `setWindowAlpha(alpha)` | 设置窗口透明度（同 `setWindowOpacity`） |
| `setWindowDraggable(draggable)` | 开 / 关鼠标拖动（默认开启） |

### 背景 / 圆角

| 方法 | 说明 |
| --- | --- |
| `setBorderRadius(radius)` | 设置圆角半径（默认 `10`） |
| `setBackgroundColor(color)` | 设置内容区背景色（默认 `Colors.BG_SECONDARY`） |

### 阴影

| 方法 | 说明 |
| --- | --- |
| `setShadowEnabled(enabled)` | 开 / 关阴影（默认开启） |
| `setShadowBlur(blur)` | 模糊半径（默认 `60`） |
| `setShadowOffset(x, y)` | 偏移量（默认 `(0, 10)`） |
| `setShadowColor(color)` | 阴影颜色（`QColor` 或颜色字符串，默认 `QColor(0,0,0,50)`） |
| `setShadow(blur, offset, color)` | 一次性配置：模糊半径、偏移量、颜色 |

### 示例：完整阴影配置

```python
window.setShadowEnabled(True)
window.setShadowBlur(60)
window.setShadowOffset(0, 10)
window.setShadowColor(QColor(0, 0, 0, 50))
window.setShadow(60, (0, 10), QColor(0, 0, 0, 50))  # 等价的一次性配置
```
