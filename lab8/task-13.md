# Задание 13. Работа с пакетами

## Использованные команды

```bash
tree --version
sudo apt update
sudo apt install tree
tree --version
tree ~/linux_lab
```

1. `tree --version` проверяет, доступна ли программа, и показывает её версию. При первой проверке оболочка сообщила `Command 'tree' not found`.
2. `sudo` даёт команде права администратора. `apt update` загружает актуальные списки пакетов из подключённых репозиториев Ubuntu. Уже установленные программы при этом не обновляются.
3. `apt install tree` загружает и устанавливает пакет `tree`. В данном случае установлен один новый пакет.
4. Повторный запуск `tree --version` показал версию `2.1.1`.
5. `tree ~/linux_lab` выводит содержимое папки проекта в виде дерева. Знак `~` обозначает домашний каталог.

## Результаты выполнения

```text
/home/ubuntu/linux_lab
├── README.txt
├── data
│   ├── list.txt
│   ├── notes.txt
│   └── report.txt
├── logs
│   ├── app.log
│   └── test.log
└── scripts
    ├── analyze.py
    ├── hello.sh
    └── main.py

4 directories, 9 files
```

В число четырёх каталогов входят сам `linux_lab` и три его подпапки. Все девять файлов на месте.
