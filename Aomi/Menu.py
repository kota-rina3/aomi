#!/usr/bin/env python
# Copyright 2023-2026 RicerVM

import math
import sys

from PyQt6.QtCore import Qt, QRectF
from PyQt6.QtGui import (QAction, QColor, QIcon, QPaintEvent, QPainter,
                         QPainterPath, QPen, QRegion, QResizeEvent)
from PyQt6.QtWidgets import QMenu
from Aomi.Color import Colors, AomiTheme, Theme


# ============================================================
# AomiMenu
# ============================================================

class AomiMenu(QMenu):
    """
    Deepin 风格右键菜单 — 圆角 + 柔和阴影 + 图标 + 快捷键 + 亮暗主题自适应。

    采用单窗口 translucent 方案（与 AomiComboBox 下拉列表同款思路）：
    菜单窗口自身设为半透明背景，四周留出阴影边距，paintEvent 里依次
    绘制柔和阴影、圆角背景，items 由 QMenu 内建逻辑绘制在边距之内。
    不再使用独立阴影窗口，因此不会有「透明窗口合成失效露出黑边」的问题。

    - 自动跟随 AomiTheme 切换亮色/暗色样式。
    - 原生支持 QIcon 图标和 QKeySequence 快捷键。
    - 子菜单（addMenu）递归继承全部特性。

    基本用法::

        menu = AomiMenu(parent)
        menu.addAction("打开")
        menu.addAction("保存")

        action = menu.add_menu_action("复制", icon=QIcon("copy.svg"), shortcut="Ctrl+C")

        menu.addSeparator()
        menu.exec(QCursor.pos())
    """

    _RADIUS = 14                 # 圆角半径
    _SHADOW = 12                 # 阴影边距（同时作为 QSS padding）
    _ALPHA_LIGHT = 15            # 亮色主题阴影最大不透明度
    _ALPHA_DARK = 90             # 暗色主题阴影最大不透明度

    # Windows 下 QMenu 弹窗不支持半透明背景，手绘阴影会渲染成实心黑框，
    # 因此 Windows 回退为「无阴影 + mask 圆角」；Linux/macOS 走 translucent 阴影。
    _SUPPORT_SHADOW = sys.platform != "win32"

    # ── 构造 & 主题 ────────────────────────────────────────────
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(
            self.windowFlags() | Qt.WindowType.NoDropShadowWindowHint
        )
        if self._SUPPORT_SHADOW:
            # 单窗口半透明背景：阴影画在窗口自身的 padding 边距内
            self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)

        # 连接到 AomiTheme，若未加载主题则使用亮色兜底
        self._theme_obj = AomiTheme.instance()
        if self._theme_obj is not None:
            self._theme_obj.themeChanged.connect(self._on_theme_changed)

        self._apply_style()
        self._apply_min_width()

    def _current_theme(self) -> Theme:
        """返回当前主题枚举，主题未加载时默认亮色。"""
        if self._theme_obj is not None:
            return self._theme_obj.current_theme
        return Theme.LIGHT

    def _is_dark(self) -> bool:
        return self._current_theme() == Theme.DARK

    def _on_theme_changed(self, _theme_name: str):
        """AomiTheme 切换时重新应用样式并强制重绘。"""
        self._apply_style()
        self.repaint()

    # ── 样式表 ─────────────────────────────────────────────────
    def _apply_style(self):
        self.setStyleSheet(self._build_stylesheet())

    def _build_stylesheet(self) -> str:
        dark = Colors.dark() if self._is_dark() else {}

        fg          = dark.get("FG_PRIMARY",  Colors.FG_PRIMARY)
        fg_disabled = dark.get("FG_DISABLED", Colors.FG_DISABLED)
        selected    = dark.get("BG_SELECTED", Colors.BG_SELECTED)
        separator   = dark.get("BORDER",      Colors.BORDER)

        # 选中文字始终白色（蓝色背景上白色可读性最好）
        selected_fg = "#FFFFFF"

        # 阴影平台用 24px 阴影边距；Windows 无阴影，仅留普通内边距
        pad = self._SHADOW if self._SUPPORT_SHADOW else 8

        return f"""
            QMenu {{
                /* 背景与阴影由 paintEvent 自绘，此处只留出阴影边距 */
                background: transparent;
                border: none;
                padding: {pad}px;
                min-width: 160px;
            }}
            QMenu::item {{
                padding: 10px 32px 10px 16px;
                border-radius: 10px;
                margin: 2px 0;
                color: {fg};
                font-size: 16px;
            }}
            QMenu::item:selected {{
                background-color: {selected};
                color: {selected_fg};
            }}
            QMenu::item:disabled {{
                color: {fg_disabled};
            }}
            QMenu::separator {{
                height: 1px;
                background-color: {separator};
                margin: 6px 14px;
            }}
            QMenu::indicator {{
                width: 16px;
                height: 16px;
            }}
            QMenu::icon {{
                padding-left: 4px;
            }}
            QMenu::right-arrow {{
                width: 12px;
                height: 12px;
                right: 14px;
            }}
        """

    def _apply_min_width(self):
        """根据字体度量设置合理的最小宽度（内容区 ≈10 个汉字 + 边距）。"""
        fm = self.fontMetrics()
        margin = self._SHADOW * 2 if self._SUPPORT_SHADOW else 16
        self.setMinimumWidth(fm.averageCharWidth() * 20 + 64 + margin)

    # ── 便捷构造 ───────────────────────────────────────────────
    def add_menu_action(
        self,
        text: str,
        *,
        icon: QIcon | None = None,
        shortcut: str | None = None,
        checkable: bool = False,
        enabled: bool = True,
        slot=None,
    ) -> QAction:
        """
        一站式创建菜单项，支持图标、快捷键、勾选、回调。

        参数:
            text: 菜单文字。
            icon: 可选图标（QIcon / QPixmap 路径字符串）。
            shortcut: 快捷键字符串，如 ``"Ctrl+C"``、``"Shift+Del"``。
            checkable: 是否为勾选项（显示 ✔ 标记）。
            enabled: 是否可点击。
            slot: 触发时的回调（也可事后通过 ``action.triggered.connect()`` 绑定）。

        返回:
            创建好的 QAction，可继续配置。
        """
        if isinstance(icon, str):
            icon = QIcon(icon)
        if icon is not None:
            action = self.addAction(icon, text)
        else:
            action = self.addAction(text)

        if shortcut:
            action.setShortcut(shortcut)
        if checkable:
            action.setCheckable(True)
        if not enabled:
            action.setEnabled(False)
        if slot is not None:
            action.triggered.connect(slot)

        return action

    # ── 子菜单 ─────────────────────────────────────────────────
    def addMenu(self, title: str) -> "AomiMenu":
        """创建子菜单 — 自动使用 AomiMenu 样式并继承主题感知。"""
        sub = AomiMenu(self)
        sub.setTitle(title)
        super().addMenu(sub)
        return sub

    # ── 圆角遮罩（仅 Windows：无 translucent，需 mask 裁四角） ──
    def resizeEvent(self, event: QResizeEvent):
        if not self._SUPPORT_SHADOW:
            region = QRegion(0, 0, self.width(), self.height(),
                             QRegion.RegionType.Rectangle)
            path = QPainterPath()
            path.addRoundedRect(QRectF(self.rect()), self._RADIUS, self._RADIUS)
            region &= QRegion(path.toFillPolygon().toPolygon())
            self.setMask(region)
        super().resizeEvent(event)

    # ── 自绘：阴影 + 圆角背景（单窗口，items 由 super 绘制） ─────
    def paintEvent(self, event: QPaintEvent):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        r = self._RADIUS
        dark = self._is_dark()

        if self._SUPPORT_SHADOW:
            s = self._SHADOW
            # 内容区（items 区域）= 窗口内缩阴影边距
            content = QRectF(self.rect()).adjusted(s, s, -s, -s)

            # 1. 柔和阴影：多层半透明描边，从内容区边缘向外衰减
            max_alpha = self._ALPHA_DARK if dark else self._ALPHA_LIGHT
            sigma = s / 2.0
            for i in range(1, s + 1):
                alpha = int(max_alpha * math.exp(-((i - 1) / sigma) ** 2))
                if alpha <= 0:
                    continue
                sr = content.adjusted(-i, -i, i, i)
                p.setPen(QPen(QColor(0, 0, 0, alpha), 1.0))
                p.setBrush(Qt.BrushStyle.NoBrush)
                p.drawRoundedRect(sr, r + i, r + i)
        else:
            # Windows：无阴影，背景铺满窗口（四角由 mask 裁掉）
            content = QRectF(self.rect())

        # 2. 圆角背景
        bg = (QColor(Colors.dark()["BG_PRIMARY"]) if dark
              else QColor(Colors.BG_PRIMARY))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(bg)
        p.drawRoundedRect(content, r, r)

        p.end()

        # 3. items（QMenu 内建绘制，落在 padding 之内）
        super().paintEvent(event)
