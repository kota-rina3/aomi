#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtWidgets import QLCDNumber

class AomiLCD(QLCDNumber):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setSegmentStyle(QLCDNumber.SegmentStyle.Flat)
        self.setStyleSheet(f"""
            QLCDNumber  {{
                color: #4B4B4B; 
                border: 1.5px solid #E3E3E3;
            }}
        """)