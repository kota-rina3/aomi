#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

from PyQt6.QtCore import QRectF, QSize, Qt, QPoint, QRect
from PyQt6.QtGui import QColor, QPainter, QMouseEvent, QPaintEvent, QPen
from PyQt6.QtWidgets import QSlider, QWidget
from Aomi.Color import Colors

# ============================================================
# AomiSlider
# ============================================================


class AomiSlider(QSlider):
    """
    Deepin 风格滑块 — 自绘轨道 + 圆角矩形手柄。

    参考 DTK DSlider 设计：实线轨道（可切虚线）、圆角矩形手柄、
    disabled 自动变灰。支持水平/垂直方向、刻度标记、键盘焦点。

    ```python
    slider = AomiSlider(Qt.Orientation.Horizontal)
    slider.setRange(0, 100)
    slider.setValue(50)
    slider.valueChanged.connect(lambda v: print(v))

    # 虚线样式
    slider.setDashPattern(5, 3)
    # 刻度
    slider.setTickInterval(10)
    slider.setTickPosition(QSlider.TickPosition.TicksBelow)
    ```
    """

    # ── 默认尺寸常量 ──
    _TRACK_THICKNESS    = 4         # 轨道线条默认粗细 (px)
    _HANDLE_SIZE        = 24        # 手柄尺寸 (px)
    _TICK_LENGTH        = 5         # 刻度线长度
    _TICK_GAP           = 4         # 刻度与轨道间距

    def __init__(self, orientation: Qt.Orientation = Qt.Orientation.Horizontal,
                 parent: QWidget | None = None):
        super().__init__(orientation, parent)
        self._track_width: int = 0               # 0=自动填满
        self._track_height: int = self._TRACK_THICKNESS
        self._dash_len: int = 0                 # 0 表示实线
        self._dash_gap: int = 0
        self._handle_size: int = self._HANDLE_SIZE
        self.setMouseTracking(True)
        # 默认尺寸：水平 200×32，垂直 32×200
        self._orient_size: QSize = QSize(200, 32)

    # ── 公开配置 API ──

    def setTrackWidth(self, w: int) -> None:
        """
        轨道矩形宽度 (px)。0 或负数 = 自动填满控件。
        水平滑块控制轨道长度，垂直滑块控制线条粗细。
        """
        self._track_width = w
        self.update()

    def trackWidth(self) -> int:
        return self._track_width

    def setTrackHeight(self, h: int) -> None:
        """
        轨道矩形高度 (px)。0 或负数 = 自动填满控件。
        水平滑块控制线条粗细，垂直滑块控制轨道长度。默认 4。
        """
        self._track_height = h if h > 0 else self._TRACK_THICKNESS
        self.update()

    def trackHeight(self) -> int:
        return self._track_height

    def setDashPattern(self, length: int, gap: int) -> None:
        """
        设置虚线样式。length=实线段 px, gap=间距 px。
        两个参数任一 ≤0 则恢复实线。
        """
        if length <= 0 or gap <= 0:
            self._dash_len = 0
            self._dash_gap = 0
        else:
            self._dash_len = max(1, length)
            self._dash_gap = max(1, gap)
        self.update()

    def dashLength(self) -> int:
        return self._dash_len

    def dashGap(self) -> int:
        return self._dash_gap

    def setHandleSizes(self, normal: int, hover: int = 0, pressed: int = 0) -> None:
        """手柄尺寸（px），最小 6。hover/pressed 参数保留兼容但已无效。"""
        self._handle_size = max(6, normal)
        self.update()

    def handleSize(self) -> int:
        return self._handle_size

    # ── 尺寸提示 ──

    def sizeHint(self) -> QSize:
        return self._orient_size

    def minimumSizeHint(self) -> QSize:
        h = self._handle_size
        if self.orientation() == Qt.Orientation.Horizontal:
            return QSize(h * 2, h + self._TRACK_THICKNESS + 4)
        else:
            return QSize(h + self._TRACK_THICKNESS + 4, h * 2)

    # ── 值计算辅助 ──

    def _ratio(self) -> float:
        """当前值在 [minimum, maximum] 中的归一化比例 [0, 1]"""
        rng = self.maximum() - self.minimum()
        if rng == 0:
            return 0.0
        return (self.value() - self.minimum()) / rng

    def _value_from_point(self, pt: QPoint) -> int:
        """根据鼠标位置反算滑块值（使用轨道实际几何）"""
        rng = self.maximum() - self.minimum()
        if rng == 0:
            return self.minimum()
        tr = self._track_rect(self._handle_size)
        if self.orientation() == Qt.Orientation.Horizontal:
            if tr.width() <= 0:
                return self.minimum()
            ratio = (pt.x() - tr.x()) / tr.width()
        else:
            if tr.height() <= 0:
                return self.minimum()
            ratio = 1.0 - (pt.y() - tr.y()) / tr.height()
        ratio = max(0.0, min(1.0, ratio))
        return self.minimum() + int(round(rng * ratio))

    def _set_value_from_point(self, pt: QPoint) -> None:
        """根据鼠标位置设置值并触发信号"""
        v = self._value_from_point(pt)
        v = max(self.minimum(), min(self.maximum(), v))
        self.setValue(v)

    # ── 轨道 / 手柄几何 ──

    def _track_thickness(self) -> int:
        """当前方向下的线条粗细"""
        if self.orientation() == Qt.Orientation.Horizontal:
            return self._track_height
        else:
            return self._track_width if self._track_width > 0 else self._track_height

    def _track_rect(self, handle_size: int) -> QRect:
        """轨道矩形（宽度/高度各自由 _track_width / _track_height 控制，0=自动）"""
        hs = handle_size // 2
        thickness = self._track_thickness()
        if self.orientation() == Qt.Orientation.Horizontal:
            w = self._track_width if self._track_width > 0 else (self.width() - handle_size)
            h = self._track_height
            x = (self.width() - w) // 2
            y = (self.height() - h) // 2
            return QRect(x, y, w, h)
        else:
            w = self._track_width if self._track_width > 0 else self._track_height
            h = self._track_height if self._track_height > 0 else (self.height() - handle_size)
            x = (self.width() - w) // 2
            y = (self.height() - h) // 2
            return QRect(x, y, w, h)

    def _filled_track_rect(self, handle_size: int) -> QRect:
        """已走过部分的轨道矩形"""
        tr = self._track_rect(handle_size)
        ratio = self._ratio()
        if self.orientation() == Qt.Orientation.Horizontal:
            return QRect(tr.x(), tr.y(), int(tr.width() * ratio), tr.height())
        else:
            filled_h = int(tr.height() * ratio)
            return QRect(tr.x(), tr.y() + tr.height() - filled_h,
                         tr.width(), filled_h)

    def _handle_center(self, handle_size: int) -> QPoint:
        """手柄中心点"""
        tr = self._track_rect(handle_size)
        ratio = self._ratio()
        if self.orientation() == Qt.Orientation.Horizontal:
            x = tr.x() + int(tr.width() * ratio)
            return QPoint(x, self.height() // 2)
        else:
            y = tr.y() + tr.height() - int(tr.height() * ratio)
            return QPoint(self.width() // 2, y)

    def _handle_rect(self, handle_size: int, center: QPoint) -> QRect:
        """手柄矩形 — 水平时竖胶囊形，垂直时横胶囊形"""
        if self.orientation() == Qt.Orientation.Horizontal:
            w = max(4, handle_size * 3 // 5)
            h = handle_size
        else:
            w = handle_size
            h = max(4, handle_size * 3 // 5)
        return QRect(center.x() - w // 2, center.y() - h // 2, w, h)

    # ── 绘制 ──

    def paintEvent(self, event: QPaintEvent) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        enabled = self.isEnabled()
        is_horiz = self.orientation() == Qt.Orientation.Horizontal

        # 颜色
        accent = QColor(Colors.ACCENT)
        track_color = QColor(Colors.BORDER)
        if not enabled:
            accent = QColor(
                max(0, min(255, accent.red() + 80)),
                max(0, min(255, accent.green() + 80)),
                max(0, min(255, accent.blue() + 80)),
            )
            track_color = QColor(
                max(0, min(255, track_color.red() + 40)),
                max(0, min(255, track_color.green() + 40)),
                max(0, min(255, track_color.blue() + 40)),
            )

        # 手柄尺寸
        handle_size = self._handle_size
        tr = self._track_rect(handle_size)
        fr = self._filled_track_rect(handle_size)
        center = self._handle_center(handle_size)

        # ── 笔刷（虚线 or 实线） ──
        if self._dash_len > 0 and self._dash_gap > 0:
            pen_style = Qt.PenStyle.CustomDashLine
            dash = [self._dash_len, self._dash_gap]
        else:
            pen_style = Qt.PenStyle.SolidLine
            dash = []

        pen = QPen(track_color, self._track_thickness(), pen_style)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        if dash:
            pen.setDashPattern(dash)

        # ── 未填充轨道 ──
        p.setPen(pen)
        p.setBrush(Qt.BrushStyle.NoBrush)
        mid = tr.center()
        if is_horiz:
            p.drawLine(tr.left(), mid.y(), tr.right(), mid.y())
        else:
            p.drawLine(mid.x(), tr.top(), mid.x(), tr.bottom())

        # ── 已填充轨道 ──
        if self._ratio() > 0.0 and fr.isValid():
            pen.setColor(accent)
            p.setPen(pen)
            if is_horiz:
                p.drawLine(fr.left(), mid.y(), fr.right(), mid.y())
            else:
                p.drawLine(mid.x(), fr.top(), mid.x(), fr.bottom())

        # ── 刻度标记 ──
        if self.tickPosition() != QSlider.TickPosition.NoTicks:
            self._draw_ticks(p, handle_size, is_horiz, track_color)

        # ── 手柄（圆角矩形） ──
        handle_rect = self._handle_rect(handle_size, center)
        radius = min(handle_rect.width(), handle_rect.height()) // 2

        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(accent)
        p.drawRoundedRect(QRectF(handle_rect), radius, radius)

        p.end()

    def _draw_ticks(self, p: QPainter, handle_size: int,
                    is_horiz: bool, color: QColor) -> None:
        """绘制刻度线"""
        interval = self.tickInterval()
        if interval <= 0:
            return
        rng = self.maximum() - self.minimum()
        if rng <= 0:
            return

        tr = self._track_rect(handle_size)
        tick_pen = QPen(color, 1, Qt.PenStyle.SolidLine)
        p.setPen(tick_pen)

        pos = self.tickPosition()
        above = (pos == QSlider.TickPosition.TicksAbove or
                 pos == QSlider.TickPosition.TicksBothSides)
        below = (pos == QSlider.TickPosition.TicksBelow or
                 pos == QSlider.TickPosition.TicksBothSides)

        v = self.minimum()
        while v <= self.maximum():
            ratio = (v - self.minimum()) / rng
            if is_horiz:
                x = tr.x() + int(tr.width() * ratio)
                if above:
                    p.drawLine(x, tr.y() - self._TICK_GAP,
                               x, tr.y() - self._TICK_GAP - self._TICK_LENGTH)
                if below:
                    p.drawLine(x, tr.y() + tr.height() + self._TICK_GAP,
                               x, tr.y() + tr.height() + self._TICK_GAP + self._TICK_LENGTH)
            else:
                y = tr.y() + tr.height() - int(tr.height() * ratio)
                if above:
                    p.drawLine(tr.x() - self._TICK_GAP, y,
                               tr.x() - self._TICK_GAP - self._TICK_LENGTH, y)
                if below:
                    p.drawLine(tr.x() + tr.width() + self._TICK_GAP, y,
                               tr.x() + tr.width() + self._TICK_GAP + self._TICK_LENGTH, y)
            v += interval

    # ── 事件处理 ──

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._set_value_from_point(event.pos())
            self._dragging = True
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if getattr(self, '_dragging', False):
            self._set_value_from_point(event.pos())
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._dragging = False
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event) -> None:
        """键盘方向键步进（支持 PageUp/PageDown 大步长）"""
        step = self.singleStep()
        if step <= 0:
            step = 1
        pg_step = self.pageStep()
        if pg_step <= 0:
            pg_step = step * 10

        delta = 0
        key = event.key()
        is_horiz = self.orientation() == Qt.Orientation.Horizontal

        if key == Qt.Key.Key_Left or key == Qt.Key.Key_Down:
            delta = -step
        elif key == Qt.Key.Key_Right or key == Qt.Key.Key_Up:
            delta = step
        elif key == Qt.Key.Key_PageDown:
            delta = -pg_step
        elif key == Qt.Key.Key_PageUp:
            delta = pg_step
        elif key == Qt.Key.Key_Home:
            self.setValue(self.minimum())
            return
        elif key == Qt.Key.Key_End:
            self.setValue(self.maximum())
            return
        else:
            super().keyPressEvent(event)
            return

        if (is_horiz and key == Qt.Key.Key_Down) or \
           (not is_horiz and key == Qt.Key.Key_Left):
            delta = -delta  # 反转方向

        self.setValue(
            max(self.minimum(), min(self.maximum(), self.value() + delta))
        )

