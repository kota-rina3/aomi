#!/usr/bin/env python
# Copyright 2023-2026 RicerVM 

import sys, os
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor
from PyQt6.QtWidgets import QApplication, QLabel, QDialog
from Aomi.ComboBox import AomiComboBox, AomiFontCombo
from Aomi.Lcd import AomiLCD
from Aomi.Calendar import AomiCalendar
from Aomi.Menu import AomiMenu
from Aomi.Notice import AomiToast
from Aomi.Edit import (AomiPlainTextEdit, AomiLineEdit, AomiTextEdit, AomiSpinBox, 
                    AomiDoubleSpinBox, AomiTimeEdit, AomiDateEdit, AomiDateTimeEdit)
from Aomi.MainWindow import AomiWindow
from Aomi.Slider import AomiSlider
from Aomi.ProgressBar import AomiProgressBar
from Aomi.Button import AomiPushButton, AomiRadioButton, AomiCheckBox, AomiDial
from Aomi.Card import AomiCard
from Aomi.Dialog import AomiPrivacyDialog
from Aomi.Color import *

class AomiWindowExample(AomiWindow):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("测试")
        self.setWindowSize(800, 600)
        self.setWindowAlpha(1)
        self.setWindowDraggable(True)
        self.setBorderRadius(16)

        self.setShadowEnabled(True)
        self.setShadow(30, (0, 5), QColor(0,0,0,60))

        self.ASlider = AomiSlider(Qt.Orientation.Horizontal, self.content)
        self.ASlider.setGeometry(10, 10, 180, 30)
        self.ASlider.setValue(80)
        self.ASlider.setTrackHeight(1)
        self.ASlider.setDashPattern(2, 2)

        self.LEt = AomiLineEdit("输入框", self.content)
        self.LEt.setGeometry(10, 50, 180, 40)

        self.PBar = AomiProgressBar(self.content)
        self.PBar.setGeometry(10, 100, 180, 30)
        self.PBar.setValue(50)

        self.dianwo = AomiPushButton("点我退出", self.content)
        self.dianwo.setGeometry(10, 140, 180, 40)
        self.dianwo.clicked.connect(self.close)

        self.combo = AomiComboBox(self.content)
        self.combo.setGeometry(10, 190, 110, 40)
        self.combo.addItems(["选项一", "选项二", "选项三"])
        self.combo.currentIndexChanged.connect(lambda i: print(i))

        self.quyu = QLabel("右键选择区域", self.content)
        self.quyu.setGeometry(10, 240, 120, 40)
        self.quyu.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.quyu.setStyleSheet("QLabel {background-color: #fcfcfc; border-radius: 5px;}")
        self.quyu.customContextMenuRequested.connect(self.chooseQUYU)

        self.rcard = AomiCard(self.content)
        self.rcard.setGeometry(10, 290, 180, 100)
        self.rcard.setCardRadius(5)
        self.rcard.enable_shadow()
        self.dia = AomiPushButton("通知", self.content)
        self.dia.setGeometry(10, 400, 180, 40)
        self.dia.clicked.connect(self.tongzhi)

    # 进程启动时先弹隐私条款：已同意过则跳过；同意则继续，不同意则直接退出进程
        if not AomiPrivacyDialog.is_agreed():
            self.dlg = AomiPrivacyDialog(title="隐私条款", title_align="center")
            self.dlg.setPrivacyText("正文正文正文正文正文正文正文正文正文正文正文正文正文正文正文正文正文正文\n正文正文正文正文正文正文")
            self.dlg.setButtonSize(140, 40)
            if self.dlg.exec() != QDialog.DialogCode.Accepted:
                sys.exit(0)

        self.editor = AomiPlainTextEdit("请输入PlainText内容……", self.content)
        self.editor.setGeometry(10, 460, 200, 35)
        self.editor.setPlainText("Hello Deepin")

        self.editor1 = AomiTextEdit("请输入Text内容……", self.content)
        self.editor1.setGeometry(10, 500, 200, 30)
        #self.editor1.setText("Hello Deepin")

        self.lcdd = AomiLCD(self.content)
        self.lcdd.setGeometry(10, 540, 180, 40)
        self.lcdd.setDigitCount(13)
        self.lcdd.display("1145141919810")

        self.xx1 = AomiRadioButton("选项1", self.content)
        self.xx1.setGeometry(250, 10, 70, 35)

        self.xx2 = AomiRadioButton("选项2", self.content)
        self.xx2.setGeometry(350, 10, 70, 35)

        self.xx3 = AomiRadioButton("选项3", self.content)
        self.xx3.setGeometry(450, 10, 70, 35)

        self.xx4 = AomiCheckBox("选项4", self.content)
        self.xx4.setGeometry(250, 50, 70, 35)

        self.xx5 = AomiCheckBox("选项5", self.content)
        self.xx5.setGeometry(350, 50, 70, 35)

        self.xx6 = AomiCheckBox("选项6", self.content)
        self.xx6.setGeometry(450, 50, 70, 35)

        self.clder = AomiCalendar(self.content)
        self.clder.setGeometry(220, 100, 400, 400)
        self.clder.setGridVisible(True)

        self.chsfont = AomiFontCombo(self.content)
        self.chsfont.setGeometry(250, 510, 280, 40)
        self.chsfont.setDefaultFont("Microsoft YaHei")
        self.chsfont.currentFontChanged.connect(lambda f: print(f.family()))

        self.spin1 = AomiSpinBox(self.content)
        self.spin1.setGeometry(550, 510, 74, 40)
        self.spin1.setValue(10)

        self.spin2 = AomiTimeEdit(self.content)
        self.spin2.setGeometry(550, 10, 120, 40)
        self.spin2.setDisplayFormat("HH:mm:ss")


        self.spin4 = AomiDateTimeEdit(self.content)
        self.spin4.setGeometry(550, 50, 180, 40)
        self.spin4.setCalendarPopup(True)

        self.spin3 = AomiDateEdit(self.content)
        self.spin3.setGeometry(630, 100, 150, 40)
        self.spin3.setCalendarPopup(True)

        self.spin5 = AomiDoubleSpinBox(self.content)
        self.spin5.setGeometry(660, 150, 120, 40)
        self.spin5.setDecimals(2)
        self.spin5.setSingleStep(0.1)

        self.xuaniu = AomiDial(self.content)
        self.xuaniu.setGeometry(660, 200, 120, 120)
        self.xuaniu.setNotchesVisible(True)
        self.xuaniu.setWrapping(True)
        self.xuaniu.setNotchTarget(10)


    def chooseQUYU(self):
        self.Menu = AomiMenu(self.quyu)
        self.Menu.setGeometry(10, 240, 120, 40)
        self.Menu.add_menu_action("林云区", slot=self.lf)
        self.Menu.add_menu_action("廿江区", slot=self.nj)
        self.Menu.add_menu_action("彩城区", slot=self.cc)
        self.Menu.add_menu_action("苏元区", slot=self.sy)
        self.Menu.addSeparator()
        self.Menu.add_menu_action("天蓝区", slot=self.tl)
        self.Menu.exec(QCursor.pos())

    

    def lf(self):
        self.quyu.setText("林云区")

    def nj(self):
        self.quyu.setText("廿江区")

    def cc(self):
        self.quyu.setText("彩城区")

    def sy(self):
        self.quyu.setText("苏元区")

    def tl(self):
        self.quyu.setText("天蓝区")
        
    def tongzhi(self):
        AomiToast.show_message(self.content, "操作成功！", duration=2000)

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    app = QApplication(sys.argv)
    content = AomiWindowExample()
    content.show()
    sys.exit(app.exec())


