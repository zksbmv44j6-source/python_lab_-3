from PyQt6.QtWidgets import (
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)

        self.title_label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.counter_label = QLabel("Количество задач: 0")

        # Временная колонка, чтобы элементы были видны (заменим в задании 4)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        temp_layout = QVBoxLayout()
        temp_layout.addWidget(self.title_label)
        temp_layout.addWidget(self.task_input)
        temp_layout.addWidget(self.add_button)
        temp_layout.addWidget(self.task_list)
        temp_layout.addWidget(self.delete_button)
        temp_layout.addWidget(self.clear_button)
        temp_layout.addWidget(self.counter_label)
        central_widget.setLayout(temp_layout)