import sys

from typing import List

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

from calculations import calculate_t, calculate_T

DEFAULT_IMAGE_PATH = "sydno.png"
ICON_PATH = "icon.png"

SHIP_TYPES: list[str] = [
    "Судно сухогрузное внутреннего плавания и смешанного (река-море)",
    "Баржи речные несамоходные",
    "Суда морские сухогрузные",
    "Суда морские сухогрузные для перевозки навалочных судов",
    "Суда морские сухогрузные с горизонтальным способом погрузки",
    "Суда морские контейнерные",
    "Танкеры морские",
    "Танкеры морские ледокольного типа",
    "Танкеры речные",
    "Газовозы"
]

class TitleScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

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
        self.title_label.setStyleSheet(
            """
            font-size: 48px;
            font-weight: bold;
            color: white;
            background-color: #1560bd; 
            padding: 20px;
            border-radius: 15px;
            """
        )
        self.title_label.setAlignment(Qt.AlignCenter)

        self.start_button = QPushButton("Перейти к расчетам")
        self.start_button.setStyleSheet(
            """
            QPushButton {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #52a8ff, stop:1 #005cb8);
                font-size: 18px;
                font-weight: bold;
                color: white;
                padding: 12px 24px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #ff512f, stop:1 #dd2476);
            }
            QPushButton:pressed {
                background: #c31432;
            }
            """
        )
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



class ChooseCalcMethodScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(10)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)

        self.label = QLabel("Выберите метод расчета:")
        self.label.setStyleSheet("font-size: 24px; font-weight:bold; color: white")
        self.label.setAlignment(Qt.AlignCenter)

        self.btn_displacement = QPushButton("По водоизмещению")
        self.btn_displacement.setStyleSheet(
            """
            QPushButton {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #52a8ff, stop:1 #005cb8);
                font-size: 18px;
                font-weight: bold;
                color: white;
                padding: 12px 24px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #ff512f, stop:1 #dd2476);
            }
            QPushButton:pressed {
                background: #c31432;
            }
            """
        )
        self.btn_displacement.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_displacement.clicked.connect(lambda: self.stack.setCurrentIndex(2))

        self.btn_mass_loads = QPushButton("По нагрузкам масс")
        self.btn_mass_loads.setStyleSheet(
            """
            QPushButton {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #52a8ff, stop:1 #005cb8);
                font-size: 18px;
                font-weight: bold;
                color: white;
                padding: 12px 24px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #ff512f, stop:1 #dd2476);
            }
            QPushButton:pressed {
                background: #c31432;
            }
            """
        )
        self.btn_mass_loads.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_mass_loads.clicked.connect(self.show_under_development)

        button_layout.addWidget(self.btn_displacement)
        button_layout.addWidget(self.btn_mass_loads)

        self.back_button = QPushButton("Вернуться назад")
        self.back_button.setStyleSheet(
            """
            QPushButton {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #52a8ff, stop:1 #005cb8);
                font-size: 18px;
                font-weight: bold;
                color: white;
                padding: 12px 24px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #ff512f, stop:1 #dd2476);
            }
            QPushButton:pressed {
                background: #c31432;
            }
            """
        )
        self.btn_mass_loads.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.back_button.clicked.connect(lambda: self.stack.setCurrentIndex(0))

        layout.addWidget(self.label)
        layout.addLayout(button_layout)
        layout.addWidget(self.back_button)
        self.setLayout(layout)

    def show_under_development(self):
        QMessageBox.information(self, "Раздел в разработке", "Раздел находится в разработке. Следите за обновлениями.")


class DisplacementCalcScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        layout = QHBoxLayout()

        label_style = "font-size: 14px; font-weight:bold; color: white"
        button_style = """
            QPushButton {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #52a8ff, stop:1 #005cb8);
                font-size: 18px;
                font-weight: bold;
                color: white;
                padding: 12px 24px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1,
                stop:0 #ff512f, stop:1 #dd2476);
            }
            QPushButton:pressed {
                background: #c31432;
            }
            """

        # === Группа для ввода данных ===
        left_group = QGroupBox("Входные данные")
        left_group.setStyleSheet(
            "QGroupBox { font-size: 18px; font-weight: bold; color: white; border: 3px solid gray; border-radius: 10px; padding: 10px; }")

        left_layout = QVBoxLayout()

        self.project_label = QLabel("Проектный номер:")
        self.project_label.setStyleSheet(label_style)
        self.project_input = QLineEdit()

        self.ship_type_label = QLabel("Тип судна:")
        self.ship_type_label.setStyleSheet(label_style)
        self.ship_type_combo = QComboBox()
        self.ship_type_combo.addItems(SHIP_TYPES)

        self.displacement_label = QLabel("Водоизмещение (D), т:")
        self.displacement_label.setStyleSheet(label_style)
        self.displacement_input = QLineEdit()

        self.length_label = QLabel("Длина (L), м:")
        self.length_label.setStyleSheet(label_style)
        self.length_input = QLineEdit()

        self.width_label = QLabel("Ширина (B), м:")
        self.width_label.setStyleSheet(label_style)
        self.width_input = QLineEdit()

        self.height_label = QLabel("Высота борта (H), м:")
        self.height_label.setStyleSheet(label_style)
        self.height_input = QLineEdit()

        self.draft_label = QLabel("Осадка (T), м:")
        self.draft_label.setStyleSheet(label_style)
        self.draft_input = QLineEdit()

        self.year_label = QLabel("Год сдачи судна:")
        self.year_label.setStyleSheet(label_style)
        self.year_input = QLineEdit()

        self.calc_button = QPushButton("Рассчитать")
        self.calc_button.setStyleSheet(button_style)
        self.calc_button.clicked.connect(self.calculate)

        back_button = QPushButton("Вернуться назад")
        back_button.setStyleSheet(button_style)
        back_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        left_layout.addWidget(self.project_label)
        left_layout.addWidget(self.project_input)
        left_layout.addWidget(self.ship_type_label)
        left_layout.addWidget(self.ship_type_combo)
        left_layout.addWidget(self.displacement_label)
        left_layout.addWidget(self.displacement_input)
        left_layout.addWidget(self.length_label)
        left_layout.addWidget(self.length_input)
        left_layout.addWidget(self.width_label)
        left_layout.addWidget(self.width_input)
        left_layout.addWidget(self.height_label)
        left_layout.addWidget(self.height_input)
        left_layout.addWidget(self.draft_label)
        left_layout.addWidget(self.draft_input)
        left_layout.addWidget(self.year_label)
        left_layout.addWidget(self.year_input)
        left_layout.addWidget(self.calc_button)
        left_layout.addWidget(back_button)

        left_group.setLayout(left_layout)

        # === Группа для результатов ===
        right_group = QGroupBox("Результаты")
        right_group.setStyleSheet(
            "QGroupBox { font-size: 18px; font-weight: bold; color: white; border: 3px solid gray; border-radius: 10px; padding: 10px; }")

        right_layout = QVBoxLayout()

        self.result_label = QLabel("Результат проектной трудоемкости (T): ")
        self.result_label.setStyleSheet(label_style)
        self.result_t_label = QLabel("Результат удельной трудоемкости (t): ")
        self.result_t_label.setStyleSheet(label_style)

        right_layout.addWidget(self.result_label)
        right_layout.addWidget(self.result_t_label)

        right_group.setLayout(right_layout)

        left_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        right_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout.addWidget(left_group)
        layout.addWidget(right_group)

        self.setLayout(layout)

    def calculate(self):
        try:
            displacement = float(self.displacement_input.text())
            ship_type = self.ship_type_combo.currentText()

            if ship_type not in SHIP_TYPES:
                raise ValueError("Выберите корректный тип судна.")

            t = calculate_t(displacement, ship_type)
            T = calculate_T(displacement, t)

            self.result_label.setText(f"Результат проектной трудоемкости (T): {T:.2f} чел.ч")
            self.result_t_label.setText(f"Результат удельной трудоемкости (t): {t:.2f} чел.ч/т")

        except ValueError as e:
            QMessageBox.critical(self, "Ошибка", f"Проверьте правильность введенных данных. Ошибка: {e}")

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор трудоемкости строительства судов")
        self.setGeometry(100, 100, 1000, 600)

        palette = QPalette()
        palette.setColor(QPalette.Window, QColor("#003357"))
        self.setPalette(palette)

        self.stack = QStackedWidget()
        self.title_screen = TitleScreen(self.stack)
        self.calc_method_screen = ChooseCalcMethodScreen(self.stack)
        self.displacement_calc_screen = DisplacementCalcScreen(self.stack)

        self.stack.addWidget(self.title_screen)
        self.stack.addWidget(self.calc_method_screen)
        self.stack.addWidget(self.displacement_calc_screen)

        self.setCentralWidget(self.stack)

def run_gui():
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.showMaximized()
    sys.exit(app.exec())

if __name__ == "__main__":
    run_gui()