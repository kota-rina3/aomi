#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtCore import Qt, QPoint
from PyQt6.QtGui import QColor, QMouseEvent
from PyQt6.QtWidgets import QWidget, QMainWindow, QVBoxLayout
from Aomi.Color import Colors, make_shadow

class AomiWindow(QMainWindow):
    """
        Deepin 风格无边框窗口，带圆角和阴影。

        ```python
        window = AomiWindowNG()
        window.setWindowTitle("My App")
        window.setWindowSize(900, 640)   # 内容区大小，阴影边距自动外扩
        window.setShadowBlur(60)
        window.show()

        窗口阴影：
        window.setShadowEnabled(True/False)   # 开关阴影
        window.setShadowBlur(60)              # 模糊半径
        window.setShadowOffset(0, 10)         # 偏移量
        window.setShadowColor(QColor(0,0,0,50))
        window.setShadow(60, (0, 10), QColor(0,0,0,50))  # 一次性配置
        ```
    """
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setWindowTitle("AomiWindow")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self._draggable = True   # 默认允许鼠标拖动
        self._drag_pos = None

        # 阴影参数
        self._shadow_enabled = True
        self._shadow_blur = 60
        self._shadow_offset = QPoint(0, 10)
        self._shadow_color = QColor(0, 0, 0, 50)
        self._content_size = None   # (w, h) 内容区尺寸

        # 外层容器：central widget，四周留出阴影边距
        self._container = QWidget(self)
        self.setCentralWidget(self._container)
        self._container_layout = QVBoxLayout(self._container)
        self._container_layout.setContentsMargins(0, 0, 0, 0)
        self._container_layout.setSpacing(0)

        # 内容容器：绘制背景 + 圆角，并承载阴影
        self.content = QWidget(self._container)
        self.content.setObjectName("aomiWindowNGContent")
        self._container_layout.addWidget(self.content, 0, Qt.AlignmentFlag.AlignCenter)

        # 内容区布局（惰性创建，供 addWidget / addLayout 使用）
        self._content_layout = None

        self._bg_color = Colors.BG_SECONDARY
        self._border_radius = 10
        self._apply_style()
        self._apply_shadow()

    # ---- 鼠标拖动窗口 ----
    def mousePressEvent(self, event: QMouseEvent):
        if self._draggable and event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent):
        if self._draggable and self._drag_pos is not None:
            delta = event.globalPosition().toPoint() - self._drag_pos
            self.move(self.pos() + delta)
            self._drag_pos = event.globalPosition().toPoint()
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent):
        self._drag_pos = None
        super().mouseReleaseEvent(event)

    # ---- 尺寸 / 透明 / 拖动 ----

    def setWindowSize(self, w: int, h: int) -> None:
        """设置内容区尺寸；窗口整体会向外扩出阴影边距。"""
        self._content_size = (w, h)
        self.content.setFixedSize(w, h)
        self._resize_window()

    def setWindowAlpha(self, alpha: float) -> None:
        return super().setWindowOpacity(alpha)

    def setWindowDraggable(self, draggable: bool) -> None:
        self._draggable = draggable
        if not draggable:
            self._drag_pos = None

    # ---- 内容区 ----

    def _ensure_content_layout(self) -> QVBoxLayout:
        """惰性创建内容区布局（仅在首次 addWidget / addLayout 时创建）。"""
        if self._content_layout is None:
            self._content_layout = QVBoxLayout(self.content)
            self._content_layout.setContentsMargins(0, 0, 0, 0)
            self._content_layout.setSpacing(0)
        return self._content_layout

    def addWidget(self, widget, stretch: int = 0, alignment=None) -> None:
        """向内容区添加控件，无需手动获取内容容器。

        ```python
        window.addWidget(AomiPushButton("确定"))
        ```
        """
        layout = self._ensure_content_layout()
        if alignment is None:
            layout.addWidget(widget, stretch)
        else:
            layout.addWidget(widget, stretch, alignment)

    def addLayout(self, layout, stretch: int = 0) -> None:
        """向内容区添加布局。"""
        self._ensure_content_layout().addLayout(layout, stretch)

    def _resize_window(self) -> None:
        """根据内容区尺寸 + 阴影边距计算窗口整体尺寸。"""
        if self._content_size is None:
            return
        w, h = self._content_size
        m = self._shadow_margin()
        super().setFixedSize(w + 2 * m, h + 2 * m)

    # ---- 背景 / 圆角 ----

    def _apply_style(self) -> None:
        # 用 objectName 选择器，避免 QWidget{} 样式泄漏到子控件
        self.content.setStyleSheet(f"""
            #aomiWindowNGContent {{
                background-color: {self._bg_color};
                border-radius: {self._border_radius}px;
            }}
        """)

    def setBorderRadius(self, radius: int) -> None:
        self._border_radius = radius
        self._apply_style()

    def setBackgroundColor(self, color: str) -> None:
        self._bg_color = color
        self._apply_style()

    # ---- 阴影 ----

    def _shadow_margin(self) -> int:
        """阴影向外延伸所需的最小边距（px）。"""
        if not self._shadow_enabled:
            return 0
        return self._shadow_blur // 2 + max(abs(self._shadow_offset.x()),
                                            abs(self._shadow_offset.y()))

    def _apply_shadow(self) -> None:
        m = self._shadow_margin()
        self._container_layout.setContentsMargins(m, m, m, m)
        if self._shadow_enabled:
            effect = make_shadow(self._shadow_blur,
                                 (self._shadow_offset.x(), self._shadow_offset.y()),
                                 self._shadow_color)
            self.content.setGraphicsEffect(effect)
        else:
            self.content.setGraphicsEffect(None)
        self._resize_window()

    def setShadowEnabled(self, enabled: bool) -> None:
        """开/关窗口阴影。"""
        self._shadow_enabled = bool(enabled)
        self._apply_shadow()

    def setShadowBlur(self, blur: int) -> None:
        """阴影模糊半径（px）。"""
        self._shadow_blur = max(0, int(blur))
        self._apply_shadow()

    def setShadowOffset(self, x: int, y: int) -> None:
        """阴影偏移量（px）。"""
        self._shadow_offset = QPoint(int(x), int(y))
        self._apply_shadow()

    def setShadowColor(self, color) -> None:
        """阴影颜色（QColor 或颜色字符串）。"""
        if isinstance(color, QColor):
            self._shadow_color = QColor(color)
        else:
            self._shadow_color = QColor(color)
        self._apply_shadow()

    def setShadow(self, blur: int, offset=(0, 0), color=QColor(0, 0, 0, 50)) -> None:
        """一次性配置阴影：模糊半径、偏移量、颜色。"""
        self._shadow_blur = max(0, int(blur))
        self._shadow_offset = QPoint(int(offset[0]), int(offset[1]))
        self._shadow_color = QColor(color)
        self._apply_shadow()
