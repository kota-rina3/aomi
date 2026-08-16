#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtCore import Qt, QTimer, QPropertyAnimation
from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout, QGraphicsOpacityEffect

# ============================================================
# AomiToast
# ============================================================

class AomiToast(QWidget):
    """
    浮层通知提示，自动消失，固定在 parent 窗口内部。

    ```python
    AomiToast.show_message(parent, "操作成功！", duration=2000)
    ```
    """

    @staticmethod
    def show_message(parent: QWidget, text: str, variant: str = "info",
                     duration: int = 2000):
        """在 parent 顶部居中显示一条 toast，作为子控件固定在窗口内。"""
        toast = _ToastWidget(parent, text, variant)
        toast.show()
        toast.raise_()
        QTimer.singleShot(duration, toast.close)


class _ToastWidget(QWidget):
    def __init__(self, parent: QWidget, text: str, variant: str):
        super().__init__(parent)
        # 作为 parent 的子控件（不设顶层窗口 flags），固定在窗口内部并跟随窗口移动
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        colors = {
            "info":    "#1A1A1A",
            "success": "#34C759",
            "warning": "#FF6D00",
            "danger":  "#FF3B30",
        }
        bg = colors.get(variant, "#1A1A1A")

        label = QLabel(text)
        label.setStyleSheet(f"""
            QLabel {{
                background-color: {bg};
                color: #FFFFFF;
                border-radius: 10px;
                padding: 10px 20px;
                font-size: 14px;
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(label)
        self.adjustSize()

        # 固定在 parent 顶部居中（相对坐标，跟随窗口移动）
        if parent:
            x = (parent.width() - self.width()) // 2
            y = 60
            self.move(max(0, x), y)

        # 淡入动画
        self._opacity = QGraphicsOpacityEffect()
        self._opacity.setOpacity(0)
        self.setGraphicsEffect(self._opacity)
        self._anim = QPropertyAnimation(self._opacity, b"opacity")
        self._anim.setDuration(200)
        self._anim.setStartValue(0)
        self._anim.setEndValue(1)
        self._anim.start()
