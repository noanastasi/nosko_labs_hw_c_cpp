# Система управління завданнями

Компактна версія семестрового проекту, яка виконує умови завдання.

## Файли

```text
db_io.py              робота з базою даних SQLite, Excel-імпорт/експорт
iface.py              формування сторінок інтерфейсу
application.py        WSGI application
main.py               запуск сервера
test_task_manager.py  unit-тести
requirements.txt      бібліотека openpyxl
```

Окремих HTML-файлів немає. HTML-шаблони записані всередині `iface.py`
як звичайні рядки Python.

## Запуск

```bash
pip install -r requirements.txt
python main.py
```

Відкрити:

```text
http://localhost:8051/
```

## Тести

```bash
python -m unittest test_task_manager.py
```

## Реалізовано

- веб-сервер через `wsgiref.simple_server`;
- створення виконавців;
- створення проектів;
- призначення учасників до проектів;
- створення завдань;
- призначення завдань виконавцям;
- пріоритети, дедлайни, статуси;
- пошук за статусом, пріоритетом, дедлайном і виконавцем;
- окрема сторінка задач конкретного користувача;
- відстеження прогресу проектів;
- графік виконання в інтерфейсі;
- збереження даних у SQLite;
- імпорт Excel-файлу;
- експорт Excel-звіту;
- діаграма у Excel-файлі.

## Структура Excel для імпорту

Програма очікує аркуші:

### Users

```text
name | work_type | salary | availability
```

### Projects

```text
name | start_date | deadline | time_branch | depends_on | status
```

### ProjectMembers

```text
project | user
```

### Tasks

```text
project | task | type | time_window | deadline | cost | dependency | max_people | priority | status | user
```

У розділі Excel є кнопка для створення прикладу такого файлу.
