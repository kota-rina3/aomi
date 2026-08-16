#!/usr/bin/env python
# Copyright 2023-2026 RicerVM

from PyQt6.QtCore import Qt, QRect
from PyQt6.QtWidgets import QCalendarWidget
from Aomi.Color import Colors

class AomiCalendar(QCalendarWidget):

    """
    Deepin 风格日历控件
    
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setGridVisible(True)
        self.setFirstDayOfWeek(Qt.DayOfWeek.Sunday)
        self.resize(400, 400)
        self.setStyleSheet(f"""
            QCalendarWidget QWidget
            {{
                background-color: {Colors.BG_PRIMARY};
                border: 1px solid #E4E4E4;
            }}

            QCalendarWidget QWidget#qt_calendar_navigationbar {{
                background-color: {Colors.BG_PRIMARY};
                height: 60px;
                border-top-left-radius: 14px;
                border-top-right-radius: 14px;
                border: none;
            }}
            QCalendarWidget QToolButton
            {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.FG_PRIMARY};
                font-size: 16px;
                border: none;
            }}
            QCalendarWidget QToolButton:hover {{
                background-color: #CECECE;
            }}
            QCalendarWidget QTableView {{
                background-color: {Colors.BG_PRIMARY};
                gridline-color: #E4E4E4;
                selection-background-color: {Colors.BG_SELECTED};
                selection-color: {Colors.BG_PRIMARY};
                outline: 2px solid {Colors.ACCENT};
            }}
            QCalendarWidget QTableView::item:selected {{
                border: 2px solid {Colors.BG_PRIMARY};
            }}
            QCalendarWidget QToolButton#qt_calendar_monthbutton, 
            QCalendarWidget QToolButton#qt_calendar_yearbutton {{
                font-size: 16px;
                background-color: transparent;
            }}
            QCalendarWidget QHeaderView::section {{
                background-color: transparent;
                color: {Colors.BG_PRIMARY}
                
            }}
        """)