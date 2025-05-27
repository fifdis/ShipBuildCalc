import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor, QCursor
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGE_PATH = os.path.join(PROJECT_ROOT, "assets", "icon.png")

class TitleScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open(os.path.join(PROJECT_ROOT, "styles", "style.css")).read())

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # голубая полоса вверху окна с названием университета
        stripe = QWidget()
        stripe.setObjectName("topStripe")
        stripe.setFixedHeight(180)
        
        stripe_layout = QHBoxLayout()
        stripe_layout.setContentsMargins(20, 0, 20, 0)
        
        university_label = QLabel("Санкт-Петербургский государственный морской технический университет")
        university_label.setObjectName("universityLabel")
        university_label.setAlignment(Qt.AlignCenter)

        university_icon_label = QLabel()
        university_icon_label.setObjectName("universityIcon")
        university_icon_label.setAlignment(Qt.AlignRight)
        pixmap = QPixmap(IMAGE_PATH)
        scaled_pixmap = pixmap.scaled(100, 172, Qt.KeepAspectRatio)
        university_icon_label.setPixmap(scaled_pixmap)
        
        stripe_layout.addWidget(university_label)
        stripe_layout.addWidget(university_icon_label)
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

        self.law_label = QLabel("В соответствии с требованиями приказа Министерства промышленности и торговли РФ №958 от 23.03.2023\n\"Об утверждении нормативов трудоемкости строительства судов\"")
        self.law_label.setObjectName("lawLabel")
        self.law_label.setAlignment(Qt.AlignCenter)
        self.law_label.setCursor(QCursor(Qt.PointingHandCursor))
        self.law_label.mousePressEvent = self.open_law_link

        self.start_button = QPushButton("Перейти к расчетам")
        self.start_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.start_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        self.author_label = QLabel("Автор: Рафальская Марина, СПбГМТУ.\nСанкт-Петербург, 2025 год")
        self.author_label.setObjectName("authorLabel")
        self.author_label.setAlignment(Qt.AlignCenter)

        content_layout.addWidget(self.title_label)
        content_layout.addWidget(self.law_label)
        content_layout.addWidget(self.start_button)
        content_layout.addWidget(self.author_label)

        content_container.setLayout(content_layout)
        main_layout.addWidget(content_container)

        self.setLayout(main_layout)

    def open_law_link(self, event):
        QDesktopServices.openUrl(QUrl("http://publication.pravo.gov.ru/Document/View/0001202304040039"))


