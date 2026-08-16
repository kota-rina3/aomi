#!/usr/bin/env python
# Copyright 2023-2026 RicerVM

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QColor
from Aomi.Color import Colors, make_shadow

# ============================================================
# AomiCard
# ============================================================

class AomiCard(QWidget):
    """圆角卡片容器"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._corner_radius = 12
        self._shadow_enabled = False
        # QWidget 默认不绘制 QSS 背景，需显式开启
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        # 先设置属性，QSS 属性选择器才能匹配到自身
        self.setProperty("cssClass", "card")
        self._apply_style()

    def _apply_style(self):
        """（重新）应用圆角样式；修改半径后需再次调用。"""
        self.setStyleSheet(f"""
            QWidget[cssClass="card"] {{
                background-color: {Colors.BG_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: {self._corner_radius}px;
            }}
        """)

    def setCardRadius(self, radius: int):
        """设置卡片圆角半径，立即重新应用样式。"""
        self._corner_radius = radius
        self._apply_style()

    def cornerRadius(self) -> int:
        """返回当前圆角半径。"""
        return self._corner_radius

    def enable_shadow(self):
        """启用卡片阴影"""
        self._shadow_enabled = True
        shadow = make_shadow(20, (0, 0), QColor(0, 0, 0, 30))
        self.setGraphicsEffect(shadow)
