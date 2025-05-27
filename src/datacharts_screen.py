import sys
import os
import pandas as pd
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox,
    QFileDialog
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor
from PySide6.QtCore import Qt
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class DatachartsScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open(os.path.join(PROJECT_ROOT, "styles", "style.css")).read())
        self.current_file = None
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        
        top_layout = QHBoxLayout()
        
        self.back_button = QPushButton("Назад")
        self.back_button.clicked.connect(self.go_back)
        top_layout.addWidget(self.back_button)
        
        self.load_button = QPushButton("Загрузить таблицу")
        self.load_button.clicked.connect(self.load_table)
        top_layout.addWidget(self.load_button)
        
        layout.addLayout(top_layout)
        
        self.table_name_label = QLabel("Нет загруженной таблицы")
        layout.addWidget(self.table_name_label)

        # Axis selection layout
        axis_layout = QHBoxLayout()
        
        # X-axis selection
        x_axis_layout = QVBoxLayout()
        x_axis_layout.addWidget(QLabel("Ось X:"))
        self.x_axis_combo = QComboBox()
        self.x_axis_combo.addItems([
            "Водоизмещение (D), т",
            "Год",
            "Количество судов одного проекта в год",
            "Порядковый номер в серии"
        ])
        x_axis_layout.addWidget(self.x_axis_combo)
        axis_layout.addLayout(x_axis_layout)
        
        # Y-axis selection
        y_axis_layout = QVBoxLayout()
        y_axis_layout.addWidget(QLabel("Ось Y:"))
        self.y_axis_combo = QComboBox()
        self.y_axis_combo.addItems([
            "Проектная трудоемкость (T), чел.ч",
            "С учетом Kt, чел.ч",
            "С учетом Kn, чел.ч",
            "С учетом Ki, чел.ч"
        ])
        y_axis_layout.addWidget(self.y_axis_combo)
        axis_layout.addLayout(y_axis_layout)
        
        layout.addLayout(axis_layout)
        
        self.draw_button = QPushButton("Построить график")
        self.draw_button.clicked.connect(self.draw_graph)
        self.draw_button.setEnabled(False)
        layout.addWidget(self.draw_button)
        
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        
        self.setLayout(layout)

    def go_back(self):
        self.stack.setCurrentIndex(self.stack.currentIndex() - 3)

    def load_table(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Выбрать файл Excel",
            "",
            "Excel-файлы (*.xlsx *.xls)"
        )
        
        if file_name:
            self.current_file = file_name
            self.table_name_label.setText(f"Загружена таблица: {os.path.basename(file_name)}")
            self.draw_button.setEnabled(True)

    def draw_graph(self):
        if not self.current_file:
            return
            
        try:
            df = pd.read_excel(self.current_file)
            
            x_column = self.x_axis_combo.currentText()
            y_column = self.y_axis_combo.currentText()
            
            # Check if selected columns exist in the dataframe
            if x_column not in df.columns or y_column not in df.columns:
                QMessageBox.critical(self, "Ошибка", "Выбранные столбцы не найдены в таблице")
                return
            
            self.figure.clear()
            
            ax = self.figure.add_subplot(111)
            ax.plot(df[x_column], df[y_column], marker='o', linestyle='-', markersize=6)
            ax.set_xlabel(x_column)
            ax.set_ylabel(y_column)
            ax.set_title(f'Зависимость {y_column} от {x_column}')
            
            self.canvas.draw()
            
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось построить график: {str(e)}")

