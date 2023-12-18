# -*- coding: utf-8 -*-
# @Datetime : 2023/12/17 17:45
# @Author   : WANGKANG
# @Email    : 1686617586@qq.com
# @Blog     : 121.41.110.43
# @File     : test_gen_ui.py
# @brief    : 测试ui.json文件的可行性
# Copyright 2023 WANGKANG, All Rights Reserved.
import json
import sys

from PyQt5 import QtWidgets
from PyQt5.QtWidgets import *


class MainWindow(QMainWindow):
    UI_PATH = '../config/ui.json'
    
    # 初始化ui
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        
        self.ui_config = None
        self.layout2 = None
        self.layout = None
        self.centralwidget = None
        self.setupUi()
        
        self.init_signal()
        
        self.setWindowTitle('your title')
        self.setMinimumSize(800, 600)
        self.statusBar().showMessage('欢迎使用', 5000)  # 底部状态栏的提醒
    
    # 信号与槽的设置
    def init_signal(self):
        pass
    
    def setupUi(self):
        self.layout = QVBoxLayout()
        self.centralwidget = QWidget(self)
        self.centralwidget.setLayout(self.layout)
        self.setCentralWidget(self.centralwidget)
        with open("../config/ui.json", 'r', encoding='utf-8') as f:
            self.ui_config = json.load(f)
        self.gen_components(self.ui_config['components'], self.layout)
        # "style": "border: 2px solid red;"
        
    def gen_components(self, config, parent):
        if not config:
            return
        WIDGETS = vars(QtWidgets)
        # print(WIDGETS)
        # layout = QHBoxLayout()
        # layout.addWidget(QPushButton("1212"))
        # layout.addWidget(QPushButton("1212222"))
        # layout.addWidget(QPushButton("123333312"))
        # parent.addLayout(layout)
        # label = QLabel()
        # label.setMaximumWidth()
        # label.setMinimumWidth()
        # label.setFixedHeight()
        for ui in config:
            if self.is_spacer(ui.get("type")):
                if self.is_horizontal_spacer(ui.get("type")):
                    spacer_item = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)  # 水平
                    parent.addItem(spacer_item)
                elif self.is_vertical_spacer(ui.get("type")):
                    spacer_item = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)  # 垂直
                    parent.addItem(spacer_item)
            else:
                component = WIDGETS[ui.get("type")](self)
                component.setObjectName(ui.get("name"))
                if ui.get("text"):
                    component.setText(ui.get("text"))
                if ui.get("style"):
                    component.setStyleSheet(ui.get("style"))
                if ui.get("range_min") and ui.get("range_max"):
                    component.setRange(ui.get("range_min"), ui.get("range_max"))
                if ui.get("value"):
                    component.setValue(ui.get("value"))
                if ui.get("min_width"):
                    component.setMinimumWidth(ui.get("min_width"))
                if ui.get("min_height"):
                    component.setMinimumHeight(ui.get("min_height"))
                if ui.get("max_width"):
                    component.setMaximumWidth(ui.get("max_width"))
                if ui.get("max_height"):
                    component.setMaximumHeight(ui.get("max_height"))
                if ui.get("fixed_width"):
                    component.setFixedWidth(ui.get("fixed_width"))
                if ui.get("fixed_height"):
                    component.setFixedHeight(ui.get("fixed_height"))
                
                if self.is_layout(ui.get("type")):
                    parent.addLayout(component)
                else:
                    parent.addWidget(component)
                
                self.gen_components(ui.get('components'), component)
    
    def is_layout(self, type_name):
        return 'Layout' in type_name
    
    def is_spacer(self, type_name):
        return "Spacer" in type_name
    
    def is_spinBox(self, type_name):
        return "QSpinBox" == type_name
    
    def is_horizontal_spacer(self, type_name):
        return "horizontal" in type_name
    
    def is_vertical_spacer(self, type_name):
        return "vertical" in type_name


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
