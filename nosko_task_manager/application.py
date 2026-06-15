# application.py
# WSGI application: приймає HTTP-запити і викликає потрібні методи.

import cgi
import os
import tempfile
from db_io import *
from iface import *


class TaskApplication:
    """Клас реалізує взаємодію з клієнтом."""
    def __init__(self, urn):
        db = TaskDB(urn)
        self.tc = TaskCollection(db)
        self.tc.create_tables()
        self.tc.create_demo()
        self.iface = TaskInterface()

    def __call__(self, environ, start_response):
        command = environ.get("PATH_INFO", "").lstrip("/")
        form = cgi.FieldStorage(fp=environ["wsgi.input"], environ=environ)

        if command == "":
            command = "start"

        method = getattr(self, command, None)

        if method:
            body = method(form)
            start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
            return [bytes(body, encoding="utf-8")]

        if command in ("task_report.xlsx", "sample_import.xlsx") and os.path.exists(command):
            with open(command, "rb") as f:
                data = f.read()
            start_response("200 OK", [("Content-Type",
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")])
            return [data]

        start_response("404 NOT FOUND", [("Content-Type", "text/plain; charset=utf-8")])
        return [bytes("Сторінку не знайдено", encoding="utf-8")]

    def start(self, form):
        return self.iface.start()

    def _main(self, message=""):
        return self.iface.main_page(self.tc.get_tasks(),
                                    self.tc.get_progress(),
                                    self.tc.get_project_members(),
                                    self.tc.status_statistics(),
                                    message)

    def task(self, form):
        return self._main()

    def create_user(self, form):
        return self.iface.user_page()

    def user_created(self, form):
        if "save" in form:
            self.tc.create_user(form.getfirst("name", ""),
                                form.getfirst("work_type", ""),
                                form.getfirst("salary", "0"),
                                form.getfirst("availability", ""))
        return self.iface.user_page("Виконавця додано")

    def create_project(self, form):
        return self.iface.project_page()

    def project_created(self, form):
        if "save" in form:
            self.tc.create_project(form.getfirst("name", ""),
                                   form.getfirst("start_date", ""),
                                   form.getfirst("deadline", ""),
                                   form.getfirst("time_branch", ""),
                                   form.getfirst("depends_on", ""),
                                   form.getfirst("status", "NEW"))
        return self.iface.project_page("Проект додано")

    def add_member(self, form):
        return self.iface.member_page(self.tc.get_users(),
                                      self.tc.get_projects(),
                                      self.tc.get_project_members())

    def member_added(self, form):
        if "save" in form:
            self.tc.add_project_member(int(form.getfirst("projectid", "0")),
                                       int(form.getfirst("userid", "0")))
        return self.iface.member_page(self.tc.get_users(),
                                      self.tc.get_projects(),
                                      self.tc.get_project_members(),
                                      "Учасника додано до проекту")

    def create_task(self, form):
        return self.iface.task_page(self.tc.get_users(), self.tc.get_projects())

    def task_created(self, form):
        if "save" in form:
            self.tc.create_task(int(form.getfirst("projectid", "0")),
                                form.getfirst("name", ""),
                                form.getfirst("task_type", ""),
                                form.getfirst("time_window", ""),
                                form.getfirst("deadline", ""),
                                form.getfirst("cost", "0"),
                                form.getfirst("dependency", ""),
                                form.getfirst("max_people", "1"),
                                form.getfirst("priority", "NORMAL"),
                                form.getfirst("status", "NEW"),
                                int(form.getfirst("userid", "0")))
        return self.iface.task_page(self.tc.get_users(), self.tc.get_projects(),
                                    "Завдання додано")

    def assign(self, form):
        if "save" in form:
            self.tc.assign_task(int(form.getfirst("taskid", "0")),
                                int(form.getfirst("userid", "0")))
        return self._main("Завдання призначено")

    def change_status(self, form):
        if "save" in form:
            self.tc.change_status(int(form.getfirst("taskid", "0")),
                                  form.getfirst("status", "NEW"))
        return self._main("Статус змінено")

    def search(self, form):
        return self.iface.search_page(self.tc.get_users(), self.tc.get_tasks())

    def search_result(self, form):
        tasks = self.tc.search_tasks(form.getfirst("status", ""),
                                     form.getfirst("priority", ""),
                                     form.getfirst("deadline", ""),
                                     int(form.getfirst("userid", "0")))
        return self.iface.search_page(self.tc.get_users(), tasks, "Результат пошуку")

    def user_tasks(self, form):
        return self.iface.user_tasks_page(self.tc.get_users(), self.tc.get_tasks())

    def user_tasks_result(self, form):
        user_id = int(form.getfirst("userid", "0"))
        tasks = self.tc.get_user_tasks(user_id)
        return self.iface.user_tasks_page(self.tc.get_users(), tasks,
                                          "Завдання вибраного користувача")

    def excel(self, form):
        return self.iface.excel_page()

    def sample_excel(self, form):
        self.tc.create_sample_excel("sample_import.xlsx")
        return self.iface.excel_page("Приклад Excel-файлу створено")

    def import_excel(self, form):
        if "excel_file" in form:
            fileitem = form["excel_file"]
            if fileitem.filename:
                fd, filename = tempfile.mkstemp(suffix=".xlsx")
                with os.fdopen(fd, "wb") as f:
                    f.write(fileitem.file.read())
                self.tc.import_excel(filename)
                os.remove(filename)
                return self.iface.excel_page("Дані з Excel імпортовано")
        return self.iface.excel_page("Файл не вибрано")

    def export_excel(self, form):
        self.tc.export_excel("task_report.xlsx")
        return self.iface.excel_page("Excel-звіт створено")
