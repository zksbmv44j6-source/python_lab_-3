from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()  # Вызываем конструктор базового класса QMainWindow
        self.init_ui()  # Вызываем метод построения интерфейса
        self.connect_signals()  # Вызываем метод подключения сигналов к обработчикам

    def init_ui(self):
        self.setWindowTitle("Менеджер задач")  # Задаём заголовок окна
        self.resize(500, 400)  # Задаём стартовый размер окна 500x400 пикселей

        central_widget = QWidget()  # Создаём центральный виджет для главного окна
        self.setCentralWidget(central_widget)  # Назначаем его центральным виджетом

        self.title_label = QLabel("Новая задача")  # Подпись над строкой ввода
        self.task_input = QLineEdit()  # Однострочное поле ввода названия задачи
        self.task_input.setPlaceholderText("Название задачи")  # Подсказка внутри пустого поля ввода

        self.add_button = QPushButton("Добавить")  # Кнопка добавления задачи
        self.task_list = QListWidget()  # Виджет списка для отображения задач
        self.delete_button = QPushButton("Удалить")  # Кнопка удаления выбранной задачи
        self.clear_button = QPushButton("Очистить всё")  # Кнопка очистки всего списка
        self.counter_label = QLabel("Количество задач: 0")  # Метка счётчика задач

        input_layout = QHBoxLayout()  # Горизонтальный слой для поля ввода и кнопки «Добавить»
        input_layout.addWidget(self.task_input)  # Добавляем поле ввода в горизонтальный слой
        input_layout.addWidget(self.add_button)  # Добавляем кнопку «Добавить» в горизонтальный слой

        buttons_layout = QHBoxLayout()  # Горизонтальный слой для кнопок управления списком
        buttons_layout.addWidget(self.delete_button)  # Добавляем кнопку «Удалить»
        buttons_layout.addWidget(self.clear_button)  # Добавляем кнопку «Очистить всё»

        main_layout = QVBoxLayout()  # Основной вертикальный слой интерфейса
        main_layout.addWidget(self.title_label)  # Добавляем подпись сверху
        main_layout.addLayout(input_layout)  # Добавляем горизонтальный ряд ввода
        main_layout.addWidget(self.task_list)  # Добавляем список задач по центру
        main_layout.addLayout(buttons_layout)  # Добавляем ряд кнопок управления
        main_layout.addWidget(self.counter_label)  # Добавляем счётчик задач внизу

        central_widget.setLayout(main_layout)  # Применяем главный слой к центральному виджету

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)  # Нажатие «Добавить» вызывает add_task
        self.task_input.returnPressed.connect(self.add_task)  # Нажатие Enter в поле ввода вызывает add_task
        self.delete_button.clicked.connect(self.delete_task)  # Нажатие «Удалить» вызывает delete_task
        self.clear_button.clicked.connect(self.clear_tasks)  # Нажатие «Очистить всё» вызывает clear_tasks

    def add_task(self):
        text = self.task_input.text().strip()  # Получаем текст из поля и убираем пробелы по краям
        if not text:  # Если после обрезки пробелов строка пустая
            QMessageBox.warning(self, "Ошибка", "Введите название задачи")  # Показываем предупреждение
            return  # Выходим из метода, не добавляя пустую задачу

        self.task_list.addItem(text)  # Добавляем новую задачу в список
        self.task_input.clear()  # Очищаем поле ввода
        self.update_counter()  # Обновляем счётчик задач

    def delete_task(self):
        row = self.task_list.currentRow()  # Получаем индекс выбранной строки (или -1, если ничего не выбрано)
        if row < 0:  # Если строка не выбрана
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления")  # Предупреждаем пользователя
            return  # Прерываем выполнение метода

        answer = QMessageBox.question(
            self,  # Родительское окно
            "Удаление",  # Заголовок окна подтверждения
            "Удалить выбранную задачу?",  # Текст вопроса
        )
        if answer == QMessageBox.StandardButton.Yes:  # Если пользователь нажал Yes
            self.task_list.takeItem(row)  # Удаляем задачу из списка по индексу
            self.update_counter()  # Обновляем счётчик задач

    def clear_tasks(self):
        if self.task_list.count() == 0:  # Если список уже пуст
            QMessageBox.information(self, "Информация", "Список задач уже пуст")  # Сообщаем пользователю
            return  # Выходим без показа диалога подтверждения

        answer = QMessageBox.question(
            self,  # Родительское окно
            "Очистка списка",  # Заголовок окна подтверждения
            "Вы действительно хотите удалить все задачи?",  # Текст вопроса
        )
        if answer == QMessageBox.StandardButton.Yes:  # Если пользователь подтвердил очистку
            self.task_list.clear()  # Очищаем все элементы из QListWidget
            self.update_counter()  # Обновляем счётчик задач

    def update_counter(self):
        count = self.task_list.count()  # Получаем актуальное количество задач в списке
        self.counter_label.setText(f"Количество задач: {count}")  # Обновляем текст метки счётчика