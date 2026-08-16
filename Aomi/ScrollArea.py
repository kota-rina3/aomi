#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtWidgets import QFrame, QScrollArea

# ============================================================
# AomiScrollArea
# ============================================================

class AomiScrollArea(QScrollArea):
    """Deepin 风格滚动区域"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setStyleSheet(f"""
            QScrollArea {{
                background: transparent;
                border: none;
            }}
        """)

