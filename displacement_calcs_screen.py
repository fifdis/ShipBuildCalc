import sys

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

from calculations import calculate_t, calculate_T, calculate_T_with_year_coefficient, calculate_T_with_ships_per_year, calculate_T_with_series_number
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
        self.result_year_label = QLabel("Год сдачи судна: ")
        self.result_ship_per_year = QLabel("Количество судов проекта, выпускаемых в год: ")
        self.result_seriality = QLabel("Порядковый номер судна в серии: ")

        self.result_label = QLabel("Результат проектной трудоемкости (T): ")
        self.result_t_label = QLabel("Результат удельной трудоемкости (t): ")
        self.result_kt_label = QLabel("С учетом поправочного коэффициента Kt: ")
        self.result_kn_label = QLabel("С учетом поправочного коэффициента Kn: ")
        self.result_ki_label = QLabel("С учетом поправочного коэффициента Ki: ")

        self.continue_calcs_button = QPushButton("Продолжить расчеты с выбранным типом судна")
        self.continue_calcs_button.clicked.connect(self.export_to_excel)

        self.excel_export_button = QPushButton("Загрузить данные в Excel")
        self.excel_export_button.clicked.connect(self.export_to_excel)

        self.export_button = QPushButton("Экспорт")
        self.export_button.clicked.connect(self.export_to_excel)


        right_layout.addWidget(self.result_type_label)
        right_layout.addWidget(self.result_project_label)
        right_layout.addWidget(self.result_displacement_label)

        right_layout.addWidget(self.result_year_label)
        right_layout.addWidget(self.result_label)
        right_layout.addWidget(self.result_t_label)
        right_layout.addWidget(self.result_kt_label)
        right_layout.addWidget(self.result_kn_label)
        right_layout.addWidget(self.result_ki_label)
        right_layout.addWidget(self.continue_calcs_button)
        right_layout.addWidget(self.excel_export_button)
        right_layout.addWidget(self.export_button)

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
            '''
            if not project:
                raise ValueError("Проектный номер обязателен.")
            '''
            if ships_per_year <= 0:
                raise ValueError("Количество судов проекта должно быть положительным числом.")
            
            if series_number <= 0:
                raise ValueError("Порядковый номер судна должен быть положительным числом.")

            t = calculate_t(displacement, ship_type)
            T = calculate_T(displacement, t)
            T_kt = calculate_T_with_year_coefficient(T, year)
            T_kn = calculate_T_with_ships_per_year(T_kt, displacement, ships_per_year)
            T_ki = calculate_T_with_series_number(T_kn, displacement, series_number)


            if t < 0 or T < 0:
                raise ValueError("Результаты не могут быть отрицательными.")

            self.show_results(t, T, T_kt, T_kn, T_ki)

        except ValueError as e:
            QMessageBox.critical(self, "Ошибка", f"Проверьте правильность введенных данных. Ошибка: {e}")

    def show_results(self, t, T, T_kt, T_kn, T_ki):
        def get_or_default(widget: QLineEdit) -> str:
            text = widget.text().strip()
            return text if text else "Не указано."

        self.result_type_label.setText(f"Тип судна: {self.ship_type}")
        self.result_project_label.setText(f"Проектный номер: {get_or_default(self.project_input)}")
        self.result_displacement_label.setText(f"Водоизмещение (D), т: {self.displacement_input.text().strip()}")

        self.result_year_label.setText(f"Год сдачи судна: {get_or_default(self.year_input)}")

        self.result_label.setText(f"Результат проектной трудоемкости (T): {T:.2f} чел.ч")
        self.result_t_label.setText(f"Результат удельной трудоемкости (t): {t:.2f} чел.ч/т")
        self.result_kt_label.setText(f"С учетом поправочного коэффициента Kt: {T_kt:.2f} чел.ч")
        self.result_kn_label.setText(f"С учетом поправочного коэффициента Kn: {T_kn:.2f} чел.ч")
        self.result_ki_label.setText(f"С учетом поправочного коэффициента Ki: {T_ki:.2f} чел.ч")

    def to_float(self, text, default=0.0):
        try:
            return float(text.strip())
        except ValueError:
            return default

    def export_to_excel(self):
        ship_type = self.ship_type
        project = self.project_input.text().strip()
        displacement = self.to_float(self.displacement_input.text())

        year = self.to_float(self.year_input.text())
        ships_per_year = self.to_float(self.ships_per_year_input.text())
        series_number = self.to_float(self.series_number_input.text())

        t_text = self.to_float(self.result_t_label.text().split(":")[-1].replace(" чел.ч/т", ""))
        T_text = self.to_float(self.result_label.text().split(":")[-1].replace(" чел.ч", ""))
        T_kt_text = self.to_float(self.result_kt_label.text().split(":")[-1].replace(" чел.ч", ""))
        T_kn_text = self.to_float(self.result_kn_label.text().split(":")[-1].replace(" чел.ч", ""))
        T_ki_text = self.to_float(self.result_ki_label.text().split(":")[-1].replace(" чел.ч", ""))


        parameters_list = [ship_type, project, displacement, year,
                         ships_per_year, series_number, t_text, T_text, T_kt_text, T_kn_text, T_ki_text]

        displacement_export(parameters_list)
        QMessageBox.information(self, "Успех", "Данные успешно добавлены в Excel.")



