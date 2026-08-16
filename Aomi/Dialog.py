#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtCore import Qt, QSettings
from PyQt6.QtGui import QMouseEvent
from PyQt6.QtWidgets import (
    QDialog, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QApplication,
)
from Aomi.Button import AomiPushButton
from Aomi.Color import *

# ============================================================
# AomiPrivacyDialog
# ============================================================

class AomiPrivacyDialog(QDialog):
    """
    Deepin 风格的隐私条款对话框，无边框圆角 + 阴影。

    默认自带两个按钮：
    - 「不同意」：关闭窗口并退出整个进程
    - 「同意」：关闭（销毁）对话框窗口

    标题通过 `title_align` 控制对齐：`"left"`（默认）或 `"center"`。
    按钮水平居中，尺寸通过 `setButtonSize(w, h)` 调整（0 表示默认）。

    ```python
    dlg = AomiPrivacyDialog(parent, title="隐私条款", title_align="center")
    dlg.setButtonSize(120, 40)
    dlg.setPrivacyText("隐私条款正文部分")
    if dlg.exec() == QDialog.DialogCode.Accepted:
        ...  # 用户同意，继续
    # 用户不同意时，进程已直接退出
    ```
    """

    def __init__(self, parent=None, title: str = "隐私条款",
                 width: int = 400, corner_radius: int = 12,
                 title_align: str = "left",
                 button_width: int = 0, button_height: int = 0):
        super().__init__(parent)
        self._corner_radius = corner_radius
        self._button_width = 0
        self._button_height = 0
        self._result_code = QDialog.DialogCode.Rejected
        self._buttons: list[QPushButton] = []

        # 支持拖动窗口（配合 mousePressEvent/mouseMoveEvent/mouseReleaseEvent）
        self._draggable = True
        self._drag_pos = None

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Dialog
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedWidth(width)

        self._build_ui(title, title_align)
        self._apply_shadow()
        self.setButtonSize(button_width, button_height)
        self._add_default_buttons()

    def _build_ui(self, title: str, title_align: str):
        # 外层容器
        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 24, 24, 24)

        self._bg = QWidget()
        self._bg.setStyleSheet(f"""
            QWidget {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: {self._corner_radius}px;
                border: 1px solid {Colors.BORDER};
            }}
        """)
        layout = QVBoxLayout(self._bg)
        layout.setContentsMargins(24, 24, 24, 20)
        layout.setSpacing(16)

        # 标题
        title_label = QLabel(title)
        title_label.setAlignment(self._title_alignment(title_align))
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
                font-weight: bold;
                color: {Colors.FG_PRIMARY};
                background: transparent;
                border: none;
            }}
        """)
        layout.addWidget(title_label)

        # 正文
        self._text_label = QLabel("")
        self._text_label.setWordWrap(True)
        self._text_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                color: {Colors.FG_SECONDARY};
                background: transparent;
                border: none;
                line-height: 1.6;
            }}
        """)
        layout.addWidget(self._text_label)

        # 按钮行（按钮水平居中：左右各一个弹性空间）
        self._btn_layout = QHBoxLayout()
        self._btn_layout.addStretch(1)
        self._btn_inner = QHBoxLayout()
        self._btn_inner.setSpacing(12)
        self._btn_layout.addLayout(self._btn_inner)
        self._btn_layout.addStretch(1)
        layout.addLayout(self._btn_layout)

        outer.addWidget(self._bg)
        self.setLayout(outer)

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

    def _apply_shadow(self):
        shadow = make_shadow(40, (0, 8), QColor(0, 0, 0, 40))
        self._bg.setGraphicsEffect(shadow)

    def setPrivacyText(self, text: str):
        self._text_label.setText(text)

    def add_button(self, text: str) -> AomiPushButton:
        """添加按钮。尺寸由 setButtonSize 设置（0 表示默认）。"""
        btn = AomiPushButton(text)
        self._apply_button_size(btn)

        self._buttons.append(btn)
        self._btn_inner.addWidget(btn)
        return btn

    def setButtonSize(self, w: int, h: int):
        """设置按钮尺寸；w/h 为 0 表示该方向不强制（宽度默认最小 80）。"""
        self._button_width = w
        self._button_height = h
        for btn in self._buttons:
            self._apply_button_size(btn)

    def _apply_button_size(self, btn: QPushButton):
        if self._button_width > 0:
            btn.setFixedWidth(self._button_width)
        else:
            btn.setMinimumWidth(80)
        if self._button_height > 0:
            btn.setFixedHeight(self._button_height)

    @staticmethod
    def _title_alignment(title_align: str) -> Qt.AlignmentFlag:
        """将 title_align 字符串转换为 Qt 对齐标志。"""
        if title_align == "center":
            return Qt.AlignmentFlag.AlignHCenter
        return Qt.AlignmentFlag.AlignLeft

    def _add_default_buttons(self):
        """默认添加「不同意」和「同意」两个按钮并连接行为。"""
        disagree = self.add_button("不同意")

        separator = QLabel()
        separator.setFixedSize(1,26)
        separator.setStyleSheet(f"background-color: {Colors.BORDER};")
        self._btn_inner.addWidget(separator)
        

        agree = self.add_button("同意")

        # 同意：接受并彻底销毁对话框（点击后不再显示）
        agree.clicked.connect(self._agree)
        # 不同意：销毁整个进程
        disagree.clicked.connect(self._quit_process)

    # 同意状态的持久化存储标识（QSettings）
    _ORG = "Aomi"
    _APP = "AomiUI"
    _AGREED_KEY = "privacy/agreed"

    @classmethod
    def _store(cls) -> QSettings:
        """返回用于记录同意状态的 QSettings 实例。"""
        return QSettings(cls._ORG, cls._APP)

    @classmethod
    def is_agreed(cls) -> bool:
        """是否已同意隐私条款（跨启动持久化）。"""
        return bool(cls._store().value(cls._AGREED_KEY, False, type=bool))

    @classmethod
    def reset_agreement(cls):
        """清除“已同意”记录，下次启动将再次显示隐私条款。"""
        cls._store().setValue(cls._AGREED_KEY, False)

    def _agree(self):
        """同意：持久化“已同意”并接受对话框，之后每次启动不再显示。"""
        self._store().setValue(self._AGREED_KEY, True)
        self.accept()
        self.deleteLater()

    def _quit_process(self):
        """不同意：关闭窗口并退出整个进程。"""
        self.reject()
        app = QApplication.instance()
        if app is not None:
            app.quit()



