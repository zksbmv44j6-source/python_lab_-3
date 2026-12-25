# Задание 15. Самостоятельная работа

## 1. Создание проекта

```bash
cd ~
pwd
mkdir server_project
cd server_project
ls -la
mkdir config data logs scripts backup
ls
```

- `cd ~` и `pwd` позволяют перейти в домашний каталог и проверить путь `/home/ubuntu`.
- `mkdir server_project` создаёт каталог, `cd server_project` открывает его.
- При первой проверке `ls -la` видны только `.` и `..`. Новая папка пуста.
- Вторая команда `mkdir` создаёт пять подпапок. Команда `ls` подтверждает их наличие.

## 2–3. Конфигурация и журнал

```bash
echo "PORT=8080" > config/server.txt
cat config/server.txt
cat > logs/server.log <<'END'
INFO Server started
WARNING High memory usage
ERROR Database unavailable
INFO Request received
WARNING Slow response
ERROR Connection timed out
END
cat logs/server.log
```

- `echo` вместе с `>` записывает номер порта в файл конфигурации. Первый `cat` выводит `PORT=8080`.
- `<<'END'` позволяет ввести несколько строк за один раз. Отдельная метка `END` завершает ввод.
- Последний `cat` показывает шесть записей. `INFO` сообщает о запуске и получении запроса, `WARNING` предупреждает о расходе памяти и медленном ответе, `ERROR` отмечает недоступность базы данных и превышение времени ожидания.

## 4–5. Поиск и подсчёт ошибок

```bash
grep "ERROR" logs/server.log
grep "ERROR" logs/server.log | wc -l
```

Первая команда отбирает строки с `ERROR`. Вторая передаёт их через `|` на вход `wc -l` для подсчёта строк.

```text
ERROR Database unavailable
ERROR Connection timed out
```

Количество строк с ошибками — 2.

## 6–7. Создание и запуск Bash-скрипта

```bash
cat > scripts/check.sh <<'END'
#!/bin/bash
cd "$(dirname "$0")/.." || exit 1
echo "Server errors"
grep "ERROR" logs/server.log
END
cat -n scripts/check.sh
ls -l scripts/check.sh
chmod u+x scripts/check.sh
./scripts/check.sh
```

Между командой записи и меткой `END` находятся четыре строки скрипта.

1. `#!/bin/bash` задаёт интерпретатор Bash.
2. `$0` содержит путь запуска скрипта. `dirname` выделяет папку скрипта, а `$(...)` подставляет результат команды. Переход на уровень выше через `/..` приводит в корень проекта. Кавычки сохраняют путь целиком. Если переход не удался, `|| exit 1` завершает скрипт с кодом ошибки.
3. `echo` выводит заголовок `Server errors`.
4. `grep` читает журнал относительно папки проекта и выводит обе строки с ошибками.

Команда `cat -n` выводит код с номерами строк. Проверка `ls -l` показала исходные права `-rw-rw-r--`. Команда `chmod u+x` разрешила владельцу запуск. При выполнении `./scripts/check.sh` появились заголовок и обе найденные строки.

## 8–10. Резервная копия, поиск журнала и структура проекта

```bash
cp config/server.txt backup/
cat backup/server.txt
cmp config/server.txt backup/server.txt && echo "Files match"
find . -type f -name "*.log"
tree .
```

- `cp` создаёт копию конфигурации с тем же именем в `backup`.
- `cat` показывает значение `PORT=8080` в копии.
- `cmp` побайтно сравнивает два файла. Благодаря `&&` сообщение `Files match` появляется только при совпадении.
- `find` ищет обычные файлы с расширением `.log` во всех подпапках текущего каталога. Найден `./logs/server.log`.
- `tree .` показывает итоговую структуру.

```text
server_project/
├── backup/
│   └── server.txt
├── config/
│   └── server.txt
├── data/
├── logs/
│   └── server.log
└── scripts/
    └── check.sh
```

## 11–12. Изменение прав и проверка

```bash
ls -l scripts/check.sh
chmod 755 scripts/check.sh
ls -l scripts/check.sh
./scripts/check.sh
```

Первый вывод `ls -l` показал `-rwxrw-r--` (764). После `chmod 755` повторная проверка показала `-rwxr-xr-x`.

- Владелец — `7` (`rwx`), разрешены чтение, изменение и выполнение.
- Группа — `5` (`r-x`), разрешены чтение и выполнение.
- Остальные — `5` (`r-x`), разрешены чтение и выполнение.

Повторный запуск подтвердил, что скрипт по-прежнему выводит обе ошибки. В проекте пять вложенных каталогов и четыре файла.
