from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

DEFAULT_IMAGE_PATH = "sydno.png"

class TitleScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open('style.css').read())

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.background_label = QLabel(self)
        self.background_label.setPixmap(QPixmap(DEFAULT_IMAGE_PATH))
        self.background_label.setScaledContents(True)
        self.background_label.setGeometry(0, 0, self.width(), self.height())

        self.opacity_effect = QGraphicsOpacityEffect()
        self.opacity_effect.setOpacity(0.8)
        self.background_label.setGraphicsEffect(self.opacity_effect)

        self.title_label = QLabel("Калькулятор трудоемкости строительства судов")
        self.title_label.setObjectName("titleLabel")
        self.title_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Перейти к расчетам")
        self.start_button.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.start_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        content_layout = QVBoxLayout()
        content_layout.setAlignment(Qt.AlignCenter)
        content_layout.setSpacing(20)
        content_layout.addWidget(self.title_label)
        content_layout.addWidget(self.start_button)

        overlay_widget = QWidget(self)
        overlay_widget.setLayout(content_layout)

        layout.addWidget(self.background_label)
        layout.addWidget(overlay_widget)

        self.setLayout(layout)


