import sys
import os

from typing import List

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QStackedWidget, QPushButton
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

from title_screen import TitleScreen
from choose_calcs_screen import ChooseCalcMethodScreen
from displacement_calcs_screen import DisplacementCalcScreen
from weights_calcs_screen import WeightsCalcScreen
from datacharts_screen import DatachartsScreen

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_PATH = os.path.join(PROJECT_ROOT, "assets", "icon.png")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор трудоемкости строительства судов")
        self.setGeometry(100, 100, 1000, 600)

        self.setWindowIcon(QIcon(ICON_PATH))

        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#b6e3fc"))
        self.setPalette(palette)

        self.stack = QStackedWidget()
        self.title_screen = TitleScreen(self.stack)
        self.calc_method_screen = ChooseCalcMethodScreen(self.stack)
        self.displacement_calc_screen = DisplacementCalcScreen(self.stack)
        self.weights_calc_screen = WeightsCalcScreen(self.stack)
        self.datacharts_screen = DatachartsScreen(self.stack)

        self.stack.addWidget(self.title_screen)
        self.stack.addWidget(self.calc_method_screen)
        self.stack.addWidget(self.displacement_calc_screen)
        self.stack.addWidget(self.weights_calc_screen)
        self.stack.addWidget(self.datacharts_screen)

        self.setCentralWidget(self.stack)

def run_gui():
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.showMaximized()
    sys.exit(app.exec())

if __name__ == "__main__":
    run_gui()