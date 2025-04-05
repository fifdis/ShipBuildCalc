import sys

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

from calculations import calculate_t, calculate_T

from ship_types import SHIP_TYPES

class DisplacementCalcScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open('style.css').read())

        layout = QHBoxLayout()

        left_group = QGroupBox("Входные данные")
        left_layout = QVBoxLayout()

        self.ship_type_label = QLabel("Тип судна:")
        self.ship_type_combo = QComboBox()
        self.ship_type_combo.addItems(SHIP_TYPES)

        self.project_label = QLabel("Проектный номер:")
        self.project_input = QLineEdit()

        self.displacement_label = QLabel("Водоизмещение (D), т:")
        self.displacement_input = QLineEdit()

        self.length_label = QLabel("Длина (L), м:")
        self.length_input = QLineEdit()

        self.width_label = QLabel("Ширина (B), м:")
        self.width_input = QLineEdit()

        self.height_label = QLabel("Высота борта (H), м:")
        self.height_input = QLineEdit()

        self.draft_label = QLabel("Осадка (T), м:")
        self.draft_input = QLineEdit()

        self.year_label = QLabel("Год сдачи судна:")
        self.year_input = QLineEdit()

        self.calc_button = QPushButton("Рассчитать")
        self.calc_button.clicked.connect(self.calculate)

        back_button = QPushButton("Вернуться назад")
        back_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        left_layout.addWidget(self.ship_type_label)
        left_layout.addWidget(self.ship_type_combo)
        left_layout.addWidget(self.project_label)
        left_layout.addWidget(self.project_input)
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

        right_layout = QVBoxLayout()

        self.result_type_label = QLabel("Тип судна: ")
        self.result_project_label = QLabel("Проектный номер: ")
        self.result_displacement_label = QLabel("Водоизмещение (D), т: ")
        self.result_length_label = QLabel("Длина (L), м: ")
        self.result_width_label = QLabel("Ширина (B), м: ")
        self.result_height_label = QLabel("Высота борта (H), м: ")
        self.result_draft_label = QLabel("Осадка (T), м: ")
        self.result_year_label = QLabel("Год сдачи судна: ")


        self.result_label = QLabel("Результат проектной трудоемкости (T): ")
        self.result_t_label = QLabel("Результат удельной трудоемкости (t): ")

        right_layout.addWidget(self.result_type_label)
        right_layout.addWidget(self.result_project_label)
        right_layout.addWidget(self.result_displacement_label)
        right_layout.addWidget(self.result_length_label)
        right_layout.addWidget(self.result_width_label)
        right_layout.addWidget(self.result_height_label)
        right_layout.addWidget(self.result_draft_label)
        right_layout.addWidget(self.result_type_label)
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

            self.show_results(t, T)

        except ValueError as e:
            QMessageBox.critical(self, "Ошибка", f"Проверьте правильность введенных данных. Ошибка: {e}")

    def show_results(self, t, T):
        self.result_type_label.setText(f"Тип судна: {self.ship_type_combo.currentText()}")
        self.result_project_label.setText(f"Проектный номер: {self.project_input.text()}")
        self.result_displacement_label.setText(f"Водоизмещение (D), т: {self.displacement_input.text()}")
        self.result_length_label.setText(f"Длина (L), м: {self.length_input.text()}")
        self.result_width_label.setText(f"Ширина (B), м: {self.width_input.text()}")
        self.result_height_label.setText(f"Высота борта (H), м: {self.height_input.text()}")
        self.result_draft_label.setText(f"Осадка (T), м: {self.draft_input.text()}")
        self.result_year_label.setText(f"Год сдачи судна: {self.year_input.text()}")

        self.result_label.setText(f"Результат проектной трудоемкости (T): {T:.2f} чел.ч")
        self.result_t_label.setText(f"Результат удельной трудоемкости (t): {t:.2f} чел.ч/т")


