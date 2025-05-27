import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMessageBox,
    QLineEdit, QComboBox, QSizePolicy, QGraphicsOpacityEffect, QGroupBox
)
from PySide6.QtGui import QIcon, Qt, QPixmap, QPalette, QColor, QCursor
from PySide6.QtCore import Qt
from ship_types import SHIP_TYPES

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class ChooseCalcMethodScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack
        self.setStyleSheet(open(os.path.join(PROJECT_ROOT, "styles", "style.css")).read())
        self.data_ship = [ ]

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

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
        pixmap = QPixmap(os.path.join(PROJECT_ROOT, "assets", "icon.png"))
        scaled_pixmap = pixmap.scaled(100, 172, Qt.KeepAspectRatio)
        university_icon_label.setPixmap(scaled_pixmap)
        
        stripe_layout.addWidget(university_label)
        stripe_layout.addWidget(university_icon_label)
        stripe.setLayout(stripe_layout)
        main_layout.addWidget(stripe)

        content_container = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setAlignment(Qt.AlignCenter)
        content_layout.setSpacing(10)

        ship_type_group = QGroupBox("Выберите тип судна")
        ship_type_group.setObjectName("typeGroup")
        ship_type_layout = QVBoxLayout()
        
        self.ship_type_combo = QComboBox()
        self.ship_type_combo.setEditable(True)
        self.ship_type_combo.setInsertPolicy(QComboBox.NoInsert)
        self.ship_type_combo.addItems(SHIP_TYPES)

        self.ship_type_info = QLabel("Классификация судов приведена в соответствии с п.1 раздела 1 настоящих нормативов")
        self.ship_type_info.setObjectName("shipInfoLabel")
        
        ship_type_layout.addWidget(self.ship_type_combo)
        ship_type_layout.addWidget(self.ship_type_info)
        ship_type_group.setLayout(ship_type_layout)
        content_layout.addWidget(ship_type_group)

        button_layout = QHBoxLayout()
        button_layout.setSpacing(20)

        self.label = QLabel("Выберите метод расчета")
        self.label.setStyleSheet("font-size: 24px; font-weight:bold; color: #030c1c")
        self.label.setAlignment(Qt.AlignCenter)

        self.btn_displacement = QPushButton("По водоизмещению\n(при отсутствии расчета нагрузок масс судна)")
        self.btn_displacement.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_displacement.clicked.connect(self.on_displacement_click)

        self.btn_mass_loads = QPushButton("По нагрузкам масс\n(при наличии расчета нагрузок масс судна)")
        self.btn_mass_loads.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_mass_loads.clicked.connect(lambda: self.show_under_development())

        button_layout.addWidget(self.btn_displacement)
        button_layout.addWidget(self.btn_mass_loads)

        self.back_button = QPushButton("Вернуться на главную")
        self.btn_mass_loads.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.back_button.clicked.connect(lambda: self.stack.setCurrentIndex(0))

        content_layout.addWidget(self.label)
        content_layout.addLayout(button_layout)
        content_layout.addWidget(self.back_button)


        spacer = QWidget()
        spacer.setFixedHeight(50)
        content_layout.addWidget(spacer)


        link_layout = QHBoxLayout()
        link_layout.addStretch() 
        
        self.next_page_link = QLabel("Перейти к анализам результатов ->")
        self.next_page_link.setObjectName("nextPageLink")
        self.next_page_link.setCursor(QCursor(Qt.PointingHandCursor))
        self.next_page_link.setAlignment(Qt.AlignRight)
        self.next_page_link.mousePressEvent = self.go_to_results_page
        
        link_layout.addWidget(self.next_page_link)
        content_layout.addLayout(link_layout)

        content_container.setLayout(content_layout)
        main_layout.addWidget(content_container)

        self.setLayout(main_layout)

    def go_to_results_page(self, event):
        self.stack.setCurrentIndex(4)

    def show_under_development(self):
        QMessageBox.information(self, "Раздел в разработке", "Раздел находится в разработке. Следите за обновлениями.")

    def on_displacement_click(self):
        ship_type = self.ship_type_combo.currentText()
        if ship_type not in SHIP_TYPES:
            QMessageBox.warning(self, "Предупреждение", "Пожалуйста, выберите тип судна перед продолжением.")
            return
        
        displacement_screen = self.stack.widget(2)
        if displacement_screen.ship_type != ship_type:
            reply = QMessageBox.question(self, "Предупреждение", 
                "Хотите начать новую серию расчетов?\nДанные по предыдущему типу судна будут потеряны.",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                displacement_screen.set_ship_type(ship_type, clear_calculations=True)
            else:
                return
        else:
            displacement_screen.set_ship_type(ship_type, clear_calculations=False)
        
        self.stack.setCurrentIndex(2)

    def on_next_page_click(self, event):
        # For now, just show a message that the page is under development
        QMessageBox.information(self, "Раздел в разработке", "Следующая страница находится в разработке. Следите за обновлениями.")
        # When ready, uncomment this line to switch to the next screen:
        # self.stack.setCurrentIndex(4)  # Assuming the new screen will be at index 4




