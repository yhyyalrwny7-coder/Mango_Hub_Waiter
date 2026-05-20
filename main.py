import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QSpinBox, QMessageBox
)
from PySide6.QtCore import Qt

MENU = [
    {"id": 1, "name": "Mango Juice",     "price": 15},
    {"id": 2, "name": "Mango Ice Cream", "price": 20},
]
orders = {}

class OrderWindow(QMainWindow):
    def __init__(self, table_num):
        super().__init__()
        self.table_num = table_num
        self.spins = {}
        self.setWindowTitle(f"Table {table_num}")
        self.resize(300, 250)

        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"Table {table_num}", alignment=Qt.AlignCenter))

        for item in MENU:
            row = QHBoxLayout()
            row.addWidget(QLabel(f"{item['name']}  ${item['price']}"))
            spin = QSpinBox()
            spin.setRange(0, 20)
            spin.valueChanged.connect(self.update_total)
            self.spins[item["id"]] = spin
            row.addWidget(spin)
            layout.addLayout(row)

        self.lbl_total = QLabel("Total: $0")
        layout.addWidget(self.lbl_total)

        btn = QPushButton("Confirm Order")
        btn.clicked.connect(self.confirm)
        layout.addWidget(btn)

        w = QWidget()
        w.setLayout(layout)
        self.setCentralWidget(w)

    def update_total(self):
        total = sum(self.spins[i["id"]].value() * i["price"] for i in MENU)
        self.lbl_total.setText(f"Total: ${total}")

    def confirm(self):
        order = [i for i in MENU if self.spins[i["id"]].value() > 0]
        if not order:
            QMessageBox.warning(self, "Empty", "Add at least one item!")
            return
        total = sum(self.spins[i["id"]].value() * i["price"] for i in order)
        orders[self.table_num] = order
        QMessageBox.information(self, "Done", f"Order saved!\nTotal: ${total}")

class TablesWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mango Hub")
        self.resize(400, 300)
        self.wins = {}

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Mango Hub", alignment=Qt.AlignCenter))
        layout.addWidget(QLabel("Select a table", alignment=Qt.AlignCenter))

        grid = QGridLayout()
        for i in range(3):
            btn = QPushButton(f"Table {i+1}")
            btn.setMinimumSize(100, 80)
            btn.clicked.connect(lambda _, t=i+1: self.open_table(t))
            grid.addWidget(btn, 0, i)
        layout.addLayout(grid)

        w = QWidget()
        w.setLayout(layout)
        self.setCentralWidget(w)

    def open_table(self, t):
        self.wins[t] = OrderWindow(t)
        self.wins[t].show()

app = QApplication(sys.argv)
window = TablesWindow()
window.show()
sys.exit(app.exec())