from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

# DEFAULT_IMAGE_PATH = "sydno.png"

class TitleScreen(QWidget):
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
        content_layout.setSpacing(20)

        self.title_label = QLabel("Калькулятор трудоемкости строительства судов")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignCenter)

        # Add test label
        self.test_label = QLabel("В соответствии с требованиями приказа Министерства промышленности и торговли РФ №958 от 23.03.2023")
        self.test_label.setObjectName("testLabel")
        self.test_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Перейти к расчетам")
        self.start_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.start_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        content_layout.addWidget(self.title_label)
        content_layout.addWidget(self.test_label)
        content_layout.addWidget(self.start_button)

        content_container.setLayout(content_layout)
        main_layout.addWidget(content_container)

        self.setLayout(main_layout)


