from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QWidget, QVBoxLayout, QStackedWidget

class FirstScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack  # Сохраняем ссылку на QStackedWidget
        layout = QVBoxLayout()
        btn = QPushButton("Перейти ко второму экрану")
        btn.clicked.connect(lambda: self.stack.setCurrentIndex(1))  # Переключение на ChooseCalcMethodScreen
        layout.addWidget(btn)
        self.setLayout(layout)

class SecondScreen(QWidget):
    def __init__(self, stack):
        super().__init__()
        self.stack = stack  # Добавляем сохранение ссылки на stack
        layout = QVBoxLayout()
        btn = QPushButton("Вернуться назад")
        btn.clicked.connect(lambda: self.stack.setCurrentIndex(0))  # Переключение на TitleScreen
        layout.addWidget(btn)
        self.setLayout(layout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Пример смены экранов")
        self.stack = QStackedWidget()  # Контейнер для экранов

        # Создаем и добавляем экраны
        self.first_screen = FirstScreen(self.stack)
        self.second_screen = SecondScreen(self.stack)

        self.stack.addWidget(self.first_screen)
        self.stack.addWidget(self.second_screen)

        self.setCentralWidget(self.stack)  # Делаем QStackedWidget центральным виджетом

app = QApplication([])
window = MainWindow()
window.show()
app.exec()

