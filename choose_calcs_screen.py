from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

class ChooseCalcMethodScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open('style.css').read())

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(10)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)

        self.label = QLabel("Выберите метод расчета:")
        self.label.setStyleSheet("font-size: 24px; font-weight:bold; color: white")
        self.label.setAlignment(Qt.AlignCenter)

        self.btn_displacement = QPushButton("По водоизмещению")
        self.btn_displacement.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_displacement.clicked.connect(lambda: self.stack.setCurrentIndex(2))

        self.btn_mass_loads = QPushButton("По нагрузкам масс")
        self.btn_mass_loads.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_mass_loads.clicked.connect(lambda: self.stack.setCurrentIndex(3))

        button_layout.addWidget(self.btn_displacement)
        button_layout.addWidget(self.btn_mass_loads)

        self.back_button = QPushButton("Вернуться назад")
        self.btn_mass_loads.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.back_button.clicked.connect(lambda: self.stack.setCurrentIndex(0))

        layout.addWidget(self.label)
        layout.addLayout(button_layout)
        layout.addWidget(self.back_button)
        self.setLayout(layout)

    def show_under_development(self):
        QMessageBox.information(self, "Раздел в разработке", "Раздел находится в разработке. Следите за обновлениями.")


