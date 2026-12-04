from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import (
    QComboBox,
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
        super().__init__()  # Вызываем конструктор родительского класса QMainWindow
        self.init_ui()  # Создаём и размещаем элементы интерфейса
        self.connect_signals()  # Связываем сигналы виджетов с методами-обработчиками

    def init_ui(self):
        self.setWindowTitle("Менеджер задач (0)")  # Заголовок окна с начальным числом задач
        self.resize(560, 420)  # Задаём размер окна 560x420 пикселей

        central_widget = QWidget()  # Создаём центральный виджет
        self.setCentralWidget(central_widget)  # Устанавливаем центральный виджет в QMainWindow

        self.title_label = QLabel("Новая задача и категория")  # Подпись над строкой ввода
        self.task_input = QLineEdit()  # Поле ввода названия задачи
        self.task_input.setPlaceholderText("Название задачи")  # Подсказка внутри поля ввода

        self.category_combo = QComboBox()  # Выпадающий список для выбора категории задачи
        self.category_combo.addItems(["Учёба", "Работа", "Личное"])  # Заполняем список категориями

        self.add_button = QPushButton("Добавить")  # Кнопка добавления задачи
        self.task_list = QListWidget()  # Список задач

        self.complete_button = QPushButton("Выполнено")  # Кнопка отметки задачи как выполненной
        self.delete_button = QPushButton("Удалить")  # Кнопка удаления выбранной задачи
        self.clear_button = QPushButton("Очистить всё")  # Кнопка очистки всего списка

        self.counter_label = QLabel("Всего задач: 0 | Выполнено: 0")  # Метка общего и выполненного числа задач

        input_layout = QHBoxLayout()  # Горизонтальный слой для ввода, категории и кнопки «Добавить»
        input_layout.addWidget(self.task_input)  # Добавляем поле ввода
        input_layout.addWidget(self.category_combo)  # Добавляем выпадающий список категорий
        input_layout.addWidget(self.add_button)  # Добавляем кнопку «Добавить»

        buttons_layout = QHBoxLayout()  # Горизонтальный слой для кнопок управления задачами
        buttons_layout.addWidget(self.complete_button)  # Добавляем кнопку «Выполнено»
        buttons_layout.addWidget(self.delete_button)  # Добавляем кнопку «Удалить»
        buttons_layout.addWidget(self.clear_button)  # Добавляем кнопку «Очистить всё»

        main_layout = QVBoxLayout()  # Основной вертикальный слой окна
        main_layout.addWidget(self.title_label)  # Добавляем заголовок блока ввода
        main_layout.addLayout(input_layout)  # Добавляем строку ввода и выбора категории
        main_layout.addWidget(self.task_list)  # Добавляем список задач
        main_layout.addLayout(buttons_layout)  # Добавляем ряд кнопок управления
        main_layout.addWidget(self.counter_label)  # Добавляем строку счётчиков внизу

        central_widget.setLayout(main_layout)  # Применяем основной слой к центральному виджету

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)  # Клик по «Добавить» вызывает add_task
        self.task_input.returnPressed.connect(self.add_task)  # Нажатие Enter в поле ввода вызывает add_task
        self.complete_button.clicked.connect(self.complete_task)  # Клик по «Выполнено» вызывает complete_task
        self.delete_button.clicked.connect(self.delete_task)  # Клик по «Удалить» вызывает delete_task
        self.clear_button.clicked.connect(self.clear_tasks)  # Клик по «Очистить всё» вызывает clear_tasks

    def add_task(self):
        text = self.task_input.text().strip()  # Считываем текст и удаляем пробелы в начале и конце
        if not text:  # Если строка пустая
            QMessageBox.warning(self, "Ошибка", "Введите название задачи")  # Показываем предупреждение
            return  # Прерываем добавление

        category = self.category_combo.currentText()  # Получаем выбранную категорию из QComboBox
        formatted_task = f"[{category}] {text}"  # Формируем строку с указанием категории

        self.task_list.addItem(formatted_task)  # Добавляем задачу в список
        self.task_input.clear()  # Очищаем поле ввода
        self.update_counter()  # Обновляем счётчики и заголовок окна

    def complete_task(self):
        item = self.task_list.currentItem()  # Получаем выбранный элемент списка
        if item is None:  # Если ни один элемент не выбран
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для отметки о выполнении")  # Предупреждаем
            return  # Прерываем выполнение

        is_done = item.data(Qt.ItemDataRole.UserRole)  # Читаем сохранённый признак выполнения задачи
        if is_done:  # Если задача уже отмечена как выполненная
            QMessageBox.information(self, "Информация", "Задача уже отмечена как выполненная")  # Сообщаем
            return  # Не применяем оформление повторно

        item.setData(Qt.ItemDataRole.UserRole, True)  # Помечаем элемент как выполненный
        item.setText(f"✓ {item.text()}")  # Добавляем отметку выполнения перед названием задачи

        font = item.font()  # Получаем текущий шрифт элемента
        font.setStrikeOut(True)  # Включаем зачёркивание текста
        item.setFont(font)  # Применяем зачёркнутый шрифт к элементу
        item.setForeground(QColor("gray"))  # Окрашиваем текст выполненной задачи в серый цвет

        self.update_counter()  # Обновляем счётчики и заголовок окна

    def delete_task(self):
        row = self.task_list.currentRow()  # Получаем индекс выбранной строки
        if row < 0:  # Если строка не выбрана
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления")  # Предупреждаем
            return  # Прерываем удаление

        answer = QMessageBox.question(
            self,  # Родительское окно
            "Удаление",  # Заголовок окна подтверждения
            "Удалить выбранную задачу?",  # Текст вопроса
        )
        if answer == QMessageBox.StandardButton.Yes:  # Если пользователь нажал Yes
            self.task_list.takeItem(row)  # Удаляем задачу из списка
            self.update_counter()  # Обновляем счётчики и заголовок окна

    def clear_tasks(self):
        if self.task_list.count() == 0:  # Если список задач пуст
            QMessageBox.information(self, "Информация", "Список задач уже пуст")  # Сообщаем
            return  # Выходим из метода

        answer = QMessageBox.question(
            self,  # Родительское окно
            "Очистка списка",  # Заголовок окна подтверждения
            "Вы действительно хотите удалить все задачи?",  # Текст вопроса
        )
        if answer == QMessageBox.StandardButton.Yes:  # Если пользователь подтвердил очистку
            self.task_list.clear()  # Очищаем весь список
            self.update_counter()  # Обновляем счётчики и заголовок окна

    def update_counter(self):
        total_count = self.task_list.count()  # Считаем общее количество задач в списке
        completed_count = 0  # Обнуляем счётчик выполненных задач

        for i in range(total_count):  # Перебираем все элементы списка по индексу
            item = self.task_list.item(i)  # Берём элемент с индексом i
            if item.data(Qt.ItemDataRole.UserRole):  # Если элемент отмечен как выполненный
                completed_count += 1  # Увеличиваем счётчик выполненных задач

        self.counter_label.setText(f"Всего задач: {total_count} | Выполнено: {completed_count}")  # Обновляем подпись
        self.setWindowTitle(f"Менеджер задач ({total_count})")  # Обновляем заголовок главного окна