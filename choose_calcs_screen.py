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

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Add blue stripe
        stripe = QWidget()
        stripe.setObjectName("topStripe")
        stripe.setFixedHeight(80)
        
        stripe_layout = QHBoxLayout()
        stripe_layout.setContentsMargins(20, 0, 20, 0)
        
        university_label = QLabel("Санкт-Петербургский государственный морской технический университет")
        university_label.setObjectName("universityLabel")
        university_label.setAlignment(Qt.AlignCenter)
        
        stripe_layout.addWidget(university_label)
        stripe.setLayout(stripe_layout)
        main_layout.addWidget(stripe)

        # Content container
        content_container = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setAlignment(Qt.AlignCenter)
        content_layout.setSpacing(10)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)

        self.label = QLabel("Выберите метод расчета:")
        self.label.setStyleSheet("font-size: 24px; font-weight:bold; color: #030c1c")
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

        content_layout.addWidget(self.label)
        content_layout.addLayout(button_layout)
        content_layout.addWidget(self.back_button)

        content_container.setLayout(content_layout)
        main_layout.addWidget(content_container)

        self.setLayout(main_layout)

    def show_under_development(self):
        QMessageBox.information(self, "Раздел в разработке", "Раздел находится в разработке. Следите за обновлениями.")


