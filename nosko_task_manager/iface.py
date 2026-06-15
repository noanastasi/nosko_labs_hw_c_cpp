# iface.py
# Клас інтерфейсу.
# Окремих HTML-файлів немає: сторінки записані як рядки всередині Python-коду.

STYLE = """
<style>
body { font-family: Arial, sans-serif; margin: 25px; }
table { border-collapse: collapse; width: 100%; margin: 15px 0; }
td, th { border: 1px solid #999; padding: 6px; }
th { background: #eeeeee; }
.menu a { margin-right: 15px; }
.msg { color: green; font-weight: bold; }
.bar { background: #4a90e2; height: 18px; color: white; padding-left: 4px; }
.chartrow { margin: 6px 0; }
</style>
"""

HTML_BEGIN = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Task Manager</title>
""" + STYLE + """
</head>
<body>
"""

HTML_END = """
</body>
</html>
"""


class TaskInterface:
    """Клас формує сторінки користувача."""

    def menu(self):
        return """
        <div class="menu">
        <a href="/task">Головна</a>
        <a href="/create_user">Додати виконавця</a>
        <a href="/create_project">Додати проект</a>
        <a href="/create_task">Додати завдання</a>
        <a href="/add_member">Учасники проекту</a>
        <a href="/search">Пошук</a>
        <a href="/user_tasks">Задачі користувача</a>
        <a href="/excel">Excel</a>
        </div>
        """

    def start(self):
        return HTML_BEGIN + """
        <h2>Система управління завданнями</h2>
        <p>Навчальний проект у середовищі WSGI web-сервера.</p>
        <p><a href="/task">Перейти до системи</a></p>
        """ + HTML_END

    def _users_options(self, users):
        out = '<option value="0">без виконавця</option>'
        for user in users:
            out += '<option value="{0}">{1}</option>'.format(user["id"], user["name"])
        return out

    def _projects_options(self, projects):
        out = '<option value="0">без проекту</option>'
        for project in projects:
            out += '<option value="{0}">{1}</option>'.format(project["id"], project["name"])
        return out

    def _tasks_table(self, tasks):
        rows = ""
        for task in tasks:
            rows += """
            <tr>
            <td>{0}</td><td>{1}</td><td>{2}</td><td>{3}</td>
            <td>{4}</td><td>{5}</td><td>{6}</td><td>{7}</td>
            <td>{8}</td><td>{9}</td><td>{10}</td><td>{11}</td>
            </tr>
            """.format(task["id"], task["project_name"], task["name"],
                       task["task_type"], task["time_window"], task["deadline"],
                       task["cost"], task["dependency"], task["max_people"],
                       task["priority"], task["status"], task["user_name"])

        return """
        <table>
        <tr>
        <th>ID</th><th>Проект</th><th>Завдання</th><th>Тип</th>
        <th>Виделка часу</th><th>Дедлайн</th><th>Вартість</th>
        <th>Залежність</th><th>К-сть людей</th><th>Пріоритет</th>
        <th>Статус</th><th>Виконавець</th>
        </tr>
        {0}
        </table>
        """.format(rows)

    def _progress_table(self, progress):
        rows = ""
        for project in progress:
            rows += "<tr><td>{0}</td><td>{1}</td><td>{2}</td><td>{3}</td><td>{4}%</td></tr>".format(
                project["name"], project["deadline"], project["total_tasks"],
                project["done_tasks"], project["progress"])

        return """
        <table>
        <tr><th>Проект</th><th>Дедлайн</th><th>Усього задач</th><th>Виконано</th><th>Прогрес</th></tr>
        {0}
        </table>
        """.format(rows)

    def _members_table(self, members):
        rows = ""
        for item in members:
            rows += "<tr><td>{0}</td><td>{1}</td></tr>".format(
                item["project_name"], item["user_name"])
        return "<table><tr><th>Проект</th><th>Учасник</th></tr>{0}</table>".format(rows)

    def _status_chart(self, stats):
        out = "<h3>Графік виконання за статусами</h3>"
        max_count = max([item["count"] for item in stats]) if stats else 1
        if max_count == 0:
            max_count = 1
        for item in stats:
            width = int(item["count"] / max_count * 400)
            out += """
            <div class="chartrow">
            {0}: {1}
            <div class="bar" style="width:{2}px">{1}</div>
            </div>
            """.format(item["status"], item["count"], width)
        return out

    def main_page(self, tasks, progress, members, stats, message=""):
        return HTML_BEGIN + """
        <h2>Система управління завданнями</h2>
        {0}
        <p class="msg">{1}</p>
        <h3>Завдання</h3>
        {2}
        <h3>Прогрес проектів</h3>
        {3}
        {4}
        <h3>Учасники проектів</h3>
        {5}

        <h3>Призначення та статус</h3>
        <form action="/assign" method="post">
        ID задачі: <input name="taskid">
        ID виконавця: <input name="userid">
        <input type="submit" name="save" value="Призначити">
        </form>

        <form action="/change_status" method="post">
        ID задачі: <input name="taskid">
        Статус:
        <select name="status">
        <option>NEW</option>
        <option>IN_PROGRESS</option>
        <option>DONE</option>
        </select>
        <input type="submit" name="save" value="Змінити статус">
        </form>
        """.format(self.menu(), message, self._tasks_table(tasks),
                   self._progress_table(progress), self._status_chart(stats),
                   self._members_table(members)) + HTML_END

    def user_page(self, message=""):
        return HTML_BEGIN + """
        <h2>Додати виконавця</h2>
        {0}
        <p class="msg">{1}</p>
        <form action="/user_created" method="post">
        <p>Ім'я: <input name="name"></p>
        <p>Тип роботи: <input name="work_type"></p>
        <p>Зарплата: <input name="salary"></p>
        <p>Присутність: <input name="availability"></p>
        <input type="submit" name="save" value="Зберегти">
        </form>
        """.format(self.menu(), message) + HTML_END

    def project_page(self, message=""):
        return HTML_BEGIN + """
        <h2>Додати проект</h2>
        {0}
        <p class="msg">{1}</p>
        <form action="/project_created" method="post">
        <p>Назва: <input name="name"></p>
        <p>Початок: <input type="date" name="start_date"></p>
        <p>Дедлайн: <input type="date" name="deadline"></p>
        <p>Гілка часу: <input name="time_branch"></p>
        <p>Зв'язок з іншим проектом: <input name="depends_on"></p>
        <p>Статус:
        <select name="status">
        <option>NEW</option>
        <option>IN_PROGRESS</option>
        <option>DONE</option>
        </select></p>
        <input type="submit" name="save" value="Зберегти">
        </form>
        """.format(self.menu(), message) + HTML_END

    def member_page(self, users, projects, members, message=""):
        return HTML_BEGIN + """
        <h2>Призначити учасника до проекту</h2>
        {0}
        <p class="msg">{1}</p>
        <form action="/member_added" method="post">
        <p>Проект: <select name="projectid">{2}</select></p>
        <p>Учасник: <select name="userid">{3}</select></p>
        <input type="submit" name="save" value="Додати">
        </form>
        <h3>Поточні учасники</h3>
        {4}
        """.format(self.menu(), message, self._projects_options(projects),
                   self._users_options(users), self._members_table(members)) + HTML_END

    def task_page(self, users, projects, message=""):
        return HTML_BEGIN + """
        <h2>Додати завдання</h2>
        {0}
        <p class="msg">{1}</p>
        <form action="/task_created" method="post">
        <p>Проект: <select name="projectid">{2}</select></p>
        <p>Назва: <input name="name"></p>
        <p>Тип: <input name="task_type"></p>
        <p>Виделка часу: <input name="time_window"></p>
        <p>Дедлайн: <input type="date" name="deadline"></p>
        <p>Вартість: <input name="cost"></p>
        <p>Залежність: <input name="dependency"></p>
        <p>Скільки людей можуть робити: <input name="max_people" value="1"></p>
        <p>Пріоритет:
        <select name="priority">
        <option>LOW</option><option>NORMAL</option><option>HIGH</option>
        </select></p>
        <p>Статус:
        <select name="status">
        <option>NEW</option><option>IN_PROGRESS</option><option>DONE</option>
        </select></p>
        <p>Виконавець: <select name="userid">{3}</select></p>
        <input type="submit" name="save" value="Зберегти">
        </form>
        """.format(self.menu(), message, self._projects_options(projects),
                   self._users_options(users)) + HTML_END

    def search_page(self, users, tasks, message=""):
        return HTML_BEGIN + """
        <h2>Пошук завдань</h2>
        {0}
        <p class="msg">{1}</p>
        <form action="/search_result" method="post">
        <p>Статус:
        <select name="status">
        <option value="">будь-який</option>
        <option>NEW</option><option>IN_PROGRESS</option><option>DONE</option>
        </select></p>
        <p>Пріоритет:
        <select name="priority">
        <option value="">будь-який</option>
        <option>LOW</option><option>NORMAL</option><option>HIGH</option>
        </select></p>
        <p>Дедлайн до: <input type="date" name="deadline"></p>
        <p>Виконавець: <select name="userid">{2}</select></p>
        <input type="submit" name="save" value="Знайти">
        </form>
        {3}
        """.format(self.menu(), message, self._users_options(users),
                   self._tasks_table(tasks)) + HTML_END

    def user_tasks_page(self, users, tasks, message=""):
        return HTML_BEGIN + """
        <h2>Список завдань для користувача</h2>
        {0}
        <p class="msg">{1}</p>
        <form action="/user_tasks_result" method="post">
        <p>Користувач: <select name="userid">{2}</select></p>
        <input type="submit" name="save" value="Показати">
        </form>
        {3}
        """.format(self.menu(), message, self._users_options(users),
                   self._tasks_table(tasks)) + HTML_END

    def excel_page(self, message=""):
        return HTML_BEGIN + """
        <h2>Excel</h2>
        {0}
        <p class="msg">{1}</p>

        <form action="/sample_excel" method="post">
        <input type="submit" name="save" value="Створити приклад Excel-файлу">
        </form>
        <p><a href="/sample_import.xlsx">Відкрити приклад Excel-файлу</a></p>

        <form action="/import_excel" method="post" enctype="multipart/form-data">
        <p>Завантажити Excel-файл:
        <input type="file" name="excel_file"></p>
        <input type="submit" name="save" value="Імпортувати">
        </form>

        <form action="/export_excel" method="post">
        <input type="submit" name="save" value="Створити Excel-звіт">
        </form>
        <p><a href="/task_report.xlsx">Відкрити Excel-звіт</a></p>
        """.format(self.menu(), message) + HTML_END
