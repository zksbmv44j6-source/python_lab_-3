# Задание 7. Поиск файлов

## Использованные команды

```bash
pwd
touch scripts/main.py scripts/analyze.py
touch data/list.txt logs/test.log
find . -type f -name "*.py"
find . -type f -name "*.txt"
find . -type f -name "*.log"
```

- `pwd` подтвердил, что поиск начинается в корне проекта `/home/ubuntu/linux_lab`.
- Две команды `touch` создали четыре пустых файла для поиска.
- `find` обходит каталог и его подпапки. Точка `.` задаёт начальную папку, `-type f` оставляет обычные файлы, `-name` задаёт шаблон имени.
- Звёздочка `*` заменяет любую часть имени до расширения. Кавычки передают шаблон программе `find` целиком.

## Результаты выполнения

- `*.py` — 2 файла, `scripts/analyze.py` и `scripts/main.py`.
- `*.txt` — 4 файла, `data/list.txt`, `data/notes.txt`, `data/report.txt` и `README.txt`.
- `*.log` — 2 файла, `logs/app.log` и `logs/test.log`.

В результаты попали и файлы из предыдущих заданий, поскольку поиск выполнялся по всему проекту.
