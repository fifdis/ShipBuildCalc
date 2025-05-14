import sys

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

from calculations import calculate_t, calculate_T, calculate_T_with_year_coefficient
from excel_export import displacement_export
from ship_types import SHIP_TYPES


class DisplacementCalcScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open('style.css').read())
        self.ship_type = None  

        layout = QHBoxLayout()

        left_group = QGroupBox("Входные данные")
        left_layout = QVBoxLayout()

        required_group = QGroupBox("Обязательные")
        required_group.setObjectName("requiredGroup")
        required_layout = QVBoxLayout()
        required_layout.setSpacing(10)

        self.ship_type_label = QLabel("Тип судна:")
        self.ship_type_value = QLabel()  

        self.displacement_label = QLabel("Водоизмещение (D), т:")
        self.displacement_input = QLineEdit()

        self.project_label = QLabel("Проектный номер:")
        self.project_input = QLineEdit()

        self.year_label = QLabel("Год сдачи судна:")
        self.year_input = QLineEdit()

        self.ships_per_year_label = QLabel("Количество судов проекта, выпускаемых в год:")
        self.ships_per_year_input = QLineEdit()

        self.series_number_label = QLabel("Порядковый номер судна в серии:")
        self.series_number_input = QLineEdit()

        required_layout.addWidget(self.ship_type_label)
        required_layout.addWidget(self.ship_type_value)
        required_layout.addWidget(self.displacement_label)
        required_layout.addWidget(self.displacement_input)
        required_layout.addWidget(self.project_label)
        required_layout.addWidget(self.project_input)
        required_layout.addWidget(self.year_label)
        required_layout.addWidget(self.year_input)
        required_layout.addWidget(self.ships_per_year_label)
        required_layout.addWidget(self.ships_per_year_input)
        required_layout.addWidget(self.series_number_label)
        required_layout.addWidget(self.series_number_input)

        required_group.setLayout(required_layout)
        '''
        optional_group = QGroupBox("Справочные")
        optional_group.setObjectName("optionalGroup")
        optional_layout = QVBoxLayout()
        optional_layout.setSpacing(10)
        
        self.length_label = QLabel("Длина (L), м:")
        self.length_input = QLineEdit()

        self.width_label = QLabel("Ширина (B), м:")
        self.width_input = QLineEdit()

        self.height_label = QLabel("Высота борта (H), м:")
        self.height_input = QLineEdit()

        self.draft_label = QLabel("Осадка (T), м:")
        self.draft_input = QLineEdit()

        optional_layout.addWidget(self.length_label)
        optional_layout.addWidget(self.length_input)
        optional_layout.addWidget(self.width_label)
        optional_layout.addWidget(self.width_input)
        optional_layout.addWidget(self.height_label)
        optional_layout.addWidget(self.height_input)
        optional_layout.addWidget(self.draft_label)
        optional_layout.addWidget(self.draft_input)

        optional_group.setLayout(optional_layout)
        '''
        self.calc_button = QPushButton("Рассчитать")
        self.calc_button.clicked.connect(self.calculate)

        back_button = QPushButton("Вернуться назад")
        back_button.clicked.connect(lambda: self.stack.setCurrentIndex(1))

        left_layout.addWidget(required_group)
        #left_layout.addWidget(optional_group)
        left_layout.addWidget(self.calc_button)
        left_layout.addWidget(back_button)

        left_group.setLayout(left_layout)

        right_group = QGroupBox("Результаты")

        right_layout = QVBoxLayout()

        self.result_type_label = QLabel("Тип судна: ")
        self.result_project_label = QLabel("Проектный номер: ")
        self.result_displacement_label = QLabel("Водоизмещение (D), т: ")
        '''
        self.result_length_label = QLabel("Длина (L), м: ")
        self.result_width_label = QLabel("Ширина (B), м: ")
        self.result_height_label = QLabel("Высота борта (H), м: ")
        self.result_draft_label = QLabel("Осадка (T), м: ")
        '''
        self.result_year_label = QLabel("Год сдачи судна: ")

        self.result_label = QLabel("Результат проектной трудоемкости (T): ")
        self.result_t_label = QLabel("Результат удельной трудоемкости (t): ")
        self.result_kt_label = QLabel("С учетом поправочного коэффициента Kt: ")

        self.excel_export_button = QPushButton("Загрузить данные в Excel")
        self.excel_export_button.clicked.connect(self.export_to_excel)

        right_layout.addWidget(self.result_type_label)
        right_layout.addWidget(self.result_project_label)
        right_layout.addWidget(self.result_displacement_label)
        '''
        right_layout.addWidget(self.result_length_label)
        right_layout.addWidget(self.result_width_label)
        right_layout.addWidget(self.result_height_label)
        right_layout.addWidget(self.result_draft_label)
        '''
        right_layout.addWidget(self.result_year_label)
        right_layout.addWidget(self.result_label)
        right_layout.addWidget(self.result_t_label)
        right_layout.addWidget(self.result_kt_label)
        right_layout.addWidget(self.excel_export_button)

        right_group.setLayout(right_layout)

        left_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        right_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout.addWidget(left_group)
        layout.addWidget(right_group)

        self.setLayout(layout)

    def set_ship_type(self, ship_type):
        self.ship_type = ship_type
        self.ship_type_value.setText(ship_type)

    def calculate(self):
        try:
            displacement = float(self.displacement_input.text())
            ship_type = self.ship_type  
            project = self.project_input.text().strip()
            year = int(self.year_input.text())
            ships_per_year = int(self.ships_per_year_input.text())
            series_number = int(self.series_number_input.text())

            if not ship_type or ship_type not in SHIP_TYPES:
                raise ValueError("Тип судна не выбран или некорректен.")
            
            if not project:
                raise ValueError("Проектный номер обязателен.")
            
            if ships_per_year <= 0:
                raise ValueError("Количество судов проекта должно быть положительным числом.")
            
            if series_number <= 0:
                raise ValueError("Порядковый номер судна должен быть положительным числом.")

            t = calculate_t(displacement, ship_type)
            T = calculate_T(displacement, t)
            T_kt = calculate_T_with_year_coefficient(T, year)

            if t < 0 or T < 0:
                raise ValueError("Результаты не могут быть отрицательными.")

            self.show_results(t, T, T_kt)

        except ValueError as e:
            QMessageBox.critical(self, "Ошибка", f"Проверьте правильность введенных данных. Ошибка: {e}")

    def show_results(self, t, T, T_kt):
        def get_or_default(widget: QLineEdit) -> str:
            text = widget.text().strip()
            return text if text else "Не указано."

        self.result_type_label.setText(f"Тип судна: {self.ship_type}")
        self.result_project_label.setText(f"Проектный номер: {get_or_default(self.project_input)}")
        self.result_displacement_label.setText(f"Водоизмещение (D), т: {self.displacement_input.text().strip()}")
        '''
        self.result_length_label.setText(f"Длина (L), м: {get_or_default(self.length_input)}")
        self.result_width_label.setText(f"Ширина (B), м: {get_or_default(self.width_input)}")
        self.result_height_label.setText(f"Высота борта (H), м: {get_or_default(self.height_input)}")
        self.result_draft_label.setText(f"Осадка (T), м: {get_or_default(self.draft_input)}")
        '''
        self.result_year_label.setText(f"Год сдачи судна: {get_or_default(self.year_input)}")

        self.result_label.setText(f"Результат проектной трудоемкости (T): {T:.2f} чел.ч")
        self.result_t_label.setText(f"Результат удельной трудоемкости (t): {t:.2f} чел.ч/т")
        self.result_kt_label.setText(f"С учетом поправочного коэффициента Kt: {T_kt:.2f}")

    def to_float(self, text, default=0.0):
        try:
            return float(text.strip())
        except ValueError:
            return default

    def export_to_excel(self):
        ship_type = self.ship_type
        project = self.project_input.text().strip()
        displacement = self.to_float(self.displacement_input.text())
        '''
        length = self.to_float(self.length_input.text())
        width = self.to_float(self.width_input.text())
        height = self.to_float(self.height_input.text())
        draft = self.to_float(self.draft_input.text())
        '''
        year = self.to_float(self.year_input.text())
        ships_per_year = self.to_float(self.ships_per_year_input.text())
        series_number = self.to_float(self.series_number_input.text())

        t_text = self.to_float(self.result_t_label.text().split(":")[-1].replace(" чел.ч/т", ""))
        T_text = self.to_float(self.result_label.text().split(":")[-1].replace(" чел.ч", ""))

        parameters_list = [ship_type, project, displacement, year,
                         ships_per_year, series_number, t_text, T_text]

        displacement_export(parameters_list)
        QMessageBox.information(self, "Успех", "Данные успешно добавлены в Excel.")



