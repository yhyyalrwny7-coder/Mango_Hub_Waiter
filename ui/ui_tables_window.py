from PySide6.QtCore import QCoreApplication, QMetaObject, QSize, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QGridLayout, QLabel, QMainWindow,
    QPushButton, QStatusBar, QVBoxLayout, QWidget
)


class Ui_TablesWindow(object):

    def setupUi(self, TablesWindow):
        TablesWindow.setObjectName("TablesWindow")
        TablesWindow.resize(660, 500)

        self.centralwidget = QWidget(TablesWindow)

        self.mainLayout = QVBoxLayout(self.centralwidget)
        self.mainLayout.setSpacing(20)
        self.mainLayout.setContentsMargins(50, 30, 50, 30)

        self.label_title = QLabel(self.centralwidget)
        f1 = QFont()
        f1.setPointSize(24)
        f1.setBold(True)
        self.label_title.setFont(f1)
        self.label_title.setAlignment(Qt.AlignCenter)
        self.mainLayout.addWidget(self.label_title)

        self.label_subtitle = QLabel(self.centralwidget)
        f2 = QFont()
        f2.setPointSize(13)
        self.label_subtitle.setFont(f2)
        self.label_subtitle.setAlignment(Qt.AlignCenter)
        self.mainLayout.addWidget(self.label_subtitle)

        self.gridLayout = QGridLayout()
        self.gridLayout.setSpacing(15)

        fb = QFont()
        fb.setPointSize(11)

        buttons = [
            ("btn_table1", "Table 1"), ("btn_table2", "Table 2"),
            ("btn_table3", "Table 3"), ("btn_table4", "Table 4"),
            ("btn_table5", "Table 5"), ("btn_table6", "Table 6"),
            ("btn_table7", "Table 7"), ("btn_table8", "Table 8"),
        ]

        for idx, (name, label) in enumerate(buttons):
            row, col = divmod(idx, 4)
            btn = QPushButton(self.centralwidget)
            btn.setText(label)
            btn.setMinimumSize(QSize(130, 85))
            btn.setFont(fb)
            self.gridLayout.addWidget(btn, row, col)
            setattr(self, name, btn)

        self.mainLayout.addLayout(self.gridLayout)

        TablesWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(TablesWindow)
        TablesWindow.setStatusBar(self.statusbar)

        self.retranslateUi(TablesWindow)
        QMetaObject.connectSlotsByName(TablesWindow)

    def retranslateUi(self, TablesWindow):
        TablesWindow.setWindowTitle(
            QCoreApplication.translate("TablesWindow", "Mango Hub - Waiter System"))
        self.label_title.setText(
            QCoreApplication.translate("TablesWindow", "Mango Hub"))
