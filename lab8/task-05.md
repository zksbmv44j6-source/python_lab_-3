# Задание 5. Копирование, перемещение и удаление

## Использованные команды

Все пути отсчитываются от `~/linux_lab`.

```bash
echo "Lab 8 notes" > data/notes.txt
ls data
touch data/report.txt
ls data
cp data/notes.txt data/copy.txt
ls data
mv data/copy.txt data/draft.txt
ls data
mv data/draft.txt logs/
ls data logs
mv logs/draft.txt scripts/
ls logs scripts
rm scripts/draft.txt
ls data logs scripts
```

- `echo` записывает текст в `notes.txt`. Команда `touch` создаёт пустой `report.txt`.
- `ls` после каждого действия показывает содержимое указанных папок.
- `cp` создаёт копию `notes.txt` с именем `copy.txt`. Первый путь указывает исходный файл, второй — место для копии.
- При первом вызове `mv` меняется только имя файла в той же папке. Имя копии становится `draft.txt`.
- Следующие два вызова `mv` переносят копию из `data` в `logs` и далее в `scripts`.
- `rm` удаляет только временную копию `scripts/draft.txt`.

## Результаты выполнения

В `data` остались `notes.txt` и `report.txt`. На этом этапе папки `logs` и `scripts` пусты. Исходный файл `notes.txt` сохранён.
