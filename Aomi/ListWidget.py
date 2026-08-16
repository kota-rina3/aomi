#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtWidgets import QListWidget
from Aomi.Color import Colors

# ============================================================
# AomiListWidget
# ============================================================

class AomiListWidget(QListWidget):
    """Deepin 风格列表"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(f"""
            QListWidget {{
                background-color: {Colors.BG_PRIMARY};
                border: 1px solid {Colors.BORDER};
                border-radius: 12px;
                padding: 4px;
                outline: none;
            }}
            QListWidget::item {{
                padding: 10px 16px;
                border-radius: 8px;
                color: {Colors.FG_PRIMARY};
            }}
            QListWidget::item:hover {{
                background-color: {Colors.BG_TERTIARY};
            }}
            QListWidget::item:selected {{
                background-color: rgba(0, 129, 255, 0.12);
                color: {Colors.FG_PRIMARY};
            }}
        """)

