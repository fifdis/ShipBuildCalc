import sys
import os

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox,
    QDialog, QDialogButtonBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt

from calculations import calculate_t, calculate_T, calculate_T_with_year_coefficient, calculate_T_with_ships_per_year, calculate_T_with_series_number
from excel_export import displacement_export
from ship_types import SHIP_TYPES

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class DisplacementCalcScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open(os.path.join(PROJECT_ROOT, "styles", "style.css")).read())
        self.ship_type = None
        self.calculations_list = [] 

        layout = QHBoxLayout()

        self.left_group = QGroupBox("Входные данные")
        self.left_layout = QVBoxLayout()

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

        self.left_layout.addWidget(required_group)
        #left_layout.addWidget(optional_group)
        self.left_layout.addWidget(self.calc_button)
        self.left_layout.addWidget(back_button)

        self.left_group.setLayout(self.left_layout)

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
        self.continue_calcs_button.clicked.connect(self.continue_calcs)

        self.export_button = QPushButton("Экспортировать накопленные данные [0]")
        self.export_button.clicked.connect(self.show_export_dialog)
        self.update_export_button_text()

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
        right_layout.addWidget(self.export_button)

        right_group.setLayout(right_layout)

        self.left_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        right_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout.addWidget(self.left_group)
        layout.addWidget(right_group)

        self.setLayout(layout)

    def set_ship_type(self, ship_type, clear_calculations=False):
        self.ship_type = ship_type
        self.ship_type_value.setText(ship_type)
        if clear_calculations:
            self.calculations_list = []
            self.clear_results()
            self.displacement_input.clear()
            self.project_input.clear()
            self.year_input.clear()
            self.ships_per_year_input.clear()
            self.series_number_input.clear()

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

    def update_excel_button_text(self):
        # Temporarily commented out as we now use the new export dialog
        # count = len(self.calculations_list)
        # self.excel_export_button.setText(f"Загрузить данные в Excel [{count}]")
        pass

    def update_export_button_text(self):
        count = len(self.calculations_list)
        self.export_button.setText(f"Экспортировать накопленные данные [{count}]")

    def show_export_dialog(self):
        if not self.calculations_list:
            if not self.result_label.text().strip() or self.result_label.text() == "Результат проектной трудоемкости (T): ":
                QMessageBox.warning(self, "Предупреждение", "Нет данных для экспорта. Сначала выполните расчет.")
                return

        dialog = QDialog(self)
        dialog.setWindowTitle("Выберите формат экспорта")
        dialog.setMinimumWidth(300)

        layout = QVBoxLayout()

        # Create buttons for each format
        excel_btn = QPushButton("Excel")
        xml_btn = QPushButton("XML")
        json_btn = QPushButton("JSON")
        csv_btn = QPushButton("CSV")

        # Disable all buttons except Excel
        xml_btn.setEnabled(False)
        json_btn.setEnabled(False)
        csv_btn.setEnabled(False)

        # Add tooltips to disabled buttons
        xml_btn.setToolTip("Функция будет доступна в будущих версиях")
        json_btn.setToolTip("Функция будет доступна в будущих версиях")
        csv_btn.setToolTip("Функция будет доступна в будущих версиях")

        # Connect Excel button to export function
        excel_btn.clicked.connect(lambda: self.handle_export("excel", dialog))

        # Add buttons to layout
        layout.addWidget(excel_btn)
        layout.addWidget(xml_btn)
        layout.addWidget(json_btn)
        layout.addWidget(csv_btn)

        # Add cancel button
        cancel_btn = QPushButton("Отмена")
        cancel_btn.clicked.connect(dialog.reject)
        layout.addWidget(cancel_btn)

        dialog.setLayout(layout)
        dialog.exec()

    def handle_export(self, format_type, dialog):
        dialog.accept()
        if format_type == "excel":
            self.export_to_excel()

    def continue_calcs(self):
        if not self.result_label.text().strip() or self.result_label.text() == "Результат проектной трудоемкости (T): ":
            QMessageBox.warning(self, "Предупреждение", "Нет данных для сохранения. Сначала выполните расчет.")
            return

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

        self.calculations_list.append(parameters_list)
        self.update_excel_button_text()
        self.update_export_button_text()
        self.clear_results()
        QMessageBox.information(self, "Успех", "Данные предыдущего расчета сохранены до выгрузки.\nМожете продолжать работу.")

    def clear_results(self):
        self.result_type_label.setText("Тип судна: ")
        self.result_project_label.setText("Проектный номер: ")
        self.result_displacement_label.setText("Водоизмещение (D), т: ")
        self.result_year_label.setText("Год сдачи судна: ")

        self.result_label.setText("Результат проектной трудоемкости (T): ")
        self.result_t_label.setText("Результат удельной трудоемкости (t): ")
        self.result_kt_label.setText("С учетом поправочного коэффициента Kt: ")
        self.result_kn_label.setText("С учетом поправочного коэффициента Kn: ")
        self.result_ki_label.setText("С учетом поправочного коэффициента Ki: ")
        

    def export_to_excel(self):
        if not self.calculations_list:
            if not self.result_label.text().strip() or self.result_label.text() == "Результат проектной трудоемкости (T): ":
                QMessageBox.warning(self, "Предупреждение", "Нет данных для экспорта. Сначала выполните расчет.")
                return
            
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
            
            self.calculations_list.append(parameters_list)
            self.update_excel_button_text()
            self.update_export_button_text()

        # Get project number from the first calculation
        project_number = self.calculations_list[0][1] if self.calculations_list else None
        
        # Export all calculations to a single Excel file
        filename = displacement_export(self.calculations_list, project_number)
        
        self.calculations_list = []
        self.update_excel_button_text()
        self.update_export_button_text()
        QMessageBox.information(self, "Успех", f"Все накопленные данные успешно добавлены в Excel.\nФайл сохранен как: {os.path.basename(filename)}")



