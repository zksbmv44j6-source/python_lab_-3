# Задание 6. Создание и анализ журнала

## Использованные команды

```bash
cat > logs/app.log <<'END'
INFO Application started
ERROR Cannot open configuration
INFO Application stopped
ERROR Connection failed
END
cat logs/app.log
grep "ERROR" logs/app.log
grep "ERROR" logs/app.log | wc -l
```

- `<<'END'` передаёт программе `cat` несколько строк текста. Отдельная строка `END` завершает ввод и в файл не попадает. Оператор `>` записывает текст в `logs/app.log`.
- Строки `INFO` сообщают о запуске и остановке приложения. Две строки `ERROR` описывают ошибки открытия конфигурации и подключения.
- `cat logs/app.log` выводит весь журнал для проверки.
- `grep "ERROR"` отбирает строки, в которых встречается `ERROR`.
- Знак `|` передаёт результат поиска команде `wc -l`. Она считает полученные строки.

## Результаты выполнения

```text
ERROR Cannot open configuration
ERROR Connection failed
```

В журнале 4 строки. Конвейер вывел `2`, так как две строки содержат `ERROR`.
