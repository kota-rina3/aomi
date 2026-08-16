#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtWidgets import QProgressBar
from Aomi.Color import Colors

# ============================================================
# AomiProgressBar
# ============================================================

class AomiProgressBar(QProgressBar):
    """Deepin 风格进度条"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTextVisible(False)
        self.setFixedHeight(20)
        self.setStyleSheet(f"""
            QProgressBar {{
                background-color: {Colors.BORDER};
                border: none;
                border-radius: 9px;
            }}
            QProgressBar::chunk {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #66C2FF,
                    stop:1 #0081FF);
                border-radius: 9px;
            }}
        """)
