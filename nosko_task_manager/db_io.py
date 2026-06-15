# db_io.py
# Робота з базою даних системи управління завданнями.

import sqlite3
import openpyxl
from openpyxl.chart import BarChart, Reference


class TaskDB:
    """Клас з'єднання з базою даних."""
    def __init__(self, urn):
        self.urn = urn
        self.conn = None

    def get_cursor(self):
        self.conn = sqlite3.connect(self.urn)
        return self.conn.cursor()

    def close(self):
        if self.conn:
            self.conn.commit()
            self.conn.close()
        self.conn = None

    def get_data_dicts(self, query, *param):
        curs = self.get_cursor()
        curs.execute(query, param)
        colnames = [desc[0] for desc in curs.description]
        rowdicts = [dict(zip(colnames, row)) for row in curs.fetchall()]
        self.close()
        return rowdicts


class TaskCollection:
    """Клас для роботи з виконавцями, проектами, учасниками і завданнями."""
    def __init__(self, db):
        self.db = db

    def create_tables(self):
        curs = self.db.get_cursor()

        curs.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            work_type TEXT,
            salary REAL DEFAULT 0,
            availability TEXT
        )
        """)

        curs.execute("""
        CREATE TABLE IF NOT EXISTS project (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            start_date TEXT,
            deadline TEXT,
            time_branch TEXT,
            depends_on TEXT,
            status TEXT DEFAULT 'NEW'
        )
        """)

        curs.execute("""
        CREATE TABLE IF NOT EXISTS project_user (
            project_id INTEGER,
            user_id INTEGER,
            PRIMARY KEY(project_id, user_id)
        )
        """)

        curs.execute("""
        CREATE TABLE IF NOT EXISTS task (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            name TEXT NOT NULL,
            task_type TEXT,
            time_window TEXT,
            deadline TEXT,
            cost REAL DEFAULT 0,
            dependency TEXT,
            max_people INTEGER DEFAULT 1,
            priority TEXT DEFAULT 'NORMAL',
            status TEXT DEFAULT 'NEW',
            user_id INTEGER
        )
        """)

        self.db.close()

    def get_users(self):
        return self.db.get_data_dicts("SELECT * FROM user ORDER BY name")

    def get_projects(self):
        return self.db.get_data_dicts("SELECT * FROM project ORDER BY deadline")

    def get_tasks(self):
        query = """
        SELECT task.id, project.name AS project_name, task.name,
               task.task_type, task.time_window, task.deadline,
               task.cost, task.dependency, task.max_people,
               task.priority, task.status, user.name AS user_name
        FROM task
        LEFT JOIN project ON task.project_id = project.id
        LEFT JOIN user ON task.user_id = user.id
        ORDER BY task.deadline, task.id
        """
        return self.db.get_data_dicts(query)

    def get_project_members(self):
        query = """
        SELECT project.name AS project_name, user.name AS user_name
        FROM project_user
        JOIN project ON project_user.project_id = project.id
        JOIN user ON project_user.user_id = user.id
        ORDER BY project.name, user.name
        """
        return self.db.get_data_dicts(query)

    def create_user(self, name, work_type, salary, availability):
        curs = self.db.get_cursor()
        curs.execute("""INSERT OR IGNORE INTO user(name, work_type, salary, availability)
                     VALUES (?, ?, ?, ?)""",
                     (name, work_type, salary or 0, availability))
        self.db.close()

    def create_project(self, name, start_date, deadline, time_branch, depends_on, status):
        curs = self.db.get_cursor()
        curs.execute("""INSERT OR IGNORE INTO project(name, start_date, deadline, time_branch, depends_on, status)
                     VALUES (?, ?, ?, ?, ?, ?)""",
                     (name, start_date, deadline, time_branch, depends_on, status))
        self.db.close()

    def add_project_member(self, project_id, user_id):
        curs = self.db.get_cursor()
        curs.execute("""INSERT OR IGNORE INTO project_user(project_id, user_id)
                     VALUES (?, ?)""", (project_id, user_id))
        self.db.close()

    def create_task(self, project_id, name, task_type, time_window, deadline,
                    cost, dependency, max_people, priority, status, user_id):
        curs = self.db.get_cursor()
        curs.execute("""INSERT INTO task(project_id, name, task_type, time_window,
                     deadline, cost, dependency, max_people, priority, status, user_id)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                     (project_id, name, task_type, time_window, deadline,
                      cost or 0, dependency, max_people or 1, priority, status, user_id))
        self.db.close()

    def assign_task(self, task_id, user_id):
        curs = self.db.get_cursor()
        curs.execute("UPDATE task SET user_id=? WHERE id=?", (user_id, task_id))
        self.db.close()

    def change_status(self, task_id, status):
        curs = self.db.get_cursor()
        curs.execute("UPDATE task SET status=? WHERE id=?", (status, task_id))
        self.db.close()

    def search_tasks(self, status, priority, deadline, user_id):
        query = """
        SELECT task.id, project.name AS project_name, task.name,
               task.task_type, task.time_window, task.deadline,
               task.cost, task.dependency, task.max_people,
               task.priority, task.status, user.name AS user_name
        FROM task
        LEFT JOIN project ON task.project_id = project.id
        LEFT JOIN user ON task.user_id = user.id
        WHERE 1=1
        """
        params = []

        if status:
            query += " AND task.status=?"
            params.append(status)
        if priority:
            query += " AND task.priority=?"
            params.append(priority)
        if deadline:
            query += " AND task.deadline<=?"
            params.append(deadline)
        if user_id:
            query += " AND task.user_id=?"
            params.append(user_id)

        query += " ORDER BY task.deadline, task.id"

        curs = self.db.get_cursor()
        curs.execute(query, params)
        colnames = [desc[0] for desc in curs.description]
        rowdicts = [dict(zip(colnames, row)) for row in curs.fetchall()]
        self.db.close()
        return rowdicts

    def get_user_tasks(self, user_id):
        return self.search_tasks("", "", "", user_id)

    def get_progress(self):
        query = """
        SELECT project.id, project.name, project.deadline,
               COUNT(task.id) AS total_tasks,
               SUM(CASE WHEN task.status='DONE' THEN 1 ELSE 0 END) AS done_tasks
        FROM project
        LEFT JOIN task ON project.id = task.project_id
        GROUP BY project.id
        ORDER BY project.deadline
        """
        projects = self.db.get_data_dicts(query)
        for project in projects:
            total = project["total_tasks"]
            done = project["done_tasks"] or 0
            project["progress"] = 0 if total == 0 else round(done / total * 100, 2)
        return projects

    def status_statistics(self):
        stats = self.db.get_data_dicts(
            "SELECT status, COUNT(*) AS count FROM task GROUP BY status")
        if not stats:
            return [{"status": "NEW", "count": 0}]
        return stats

    def export_excel(self, filename):
        wb = openpyxl.Workbook()

        ws = wb.active
        ws.title = "Tasks"
        ws.append(["id", "project", "task", "type", "time_window", "deadline",
                   "cost", "dependency", "max_people", "priority", "status", "user"])

        for task in self.get_tasks():
            ws.append([task["id"], task["project_name"], task["name"],
                       task["task_type"], task["time_window"], task["deadline"],
                       task["cost"], task["dependency"], task["max_people"],
                       task["priority"], task["status"], task["user_name"]])

        ws2 = wb.create_sheet("Projects")
        ws2.append(["project", "deadline", "total_tasks", "done_tasks", "progress"])
        for project in self.get_progress():
            ws2.append([project["name"], project["deadline"], project["total_tasks"],
                        project["done_tasks"], project["progress"]])

        ws3 = wb.create_sheet("Members")
        ws3.append(["project", "user"])
        for member in self.get_project_members():
            ws3.append([member["project_name"], member["user_name"]])

        ws4 = wb.create_sheet("Statistics")
        ws4.append(["status", "count"])
        for item in self.status_statistics():
            ws4.append([item["status"], item["count"]])

        if ws4.max_row >= 2:
            chart = BarChart()
            chart.title = "Tasks by status"
            chart.x_axis.title = "Status"
            chart.y_axis.title = "Count"
            data = Reference(ws4, min_col=2, min_row=1, max_row=ws4.max_row)
            cats = Reference(ws4, min_col=1, min_row=2, max_row=ws4.max_row)
            chart.add_data(data, titles_from_data=True)
            chart.set_categories(cats)
            ws4.add_chart(chart, "D2")

        wb.save(filename)

    def _find_id_by_name(self, table, name):
        if not name:
            return 0
        rows = self.db.get_data_dicts("SELECT id FROM " + table + " WHERE name=?", name)
        return rows[0]["id"] if rows else 0

    def import_excel(self, filename):
        wb = openpyxl.load_workbook(filename)

        if "Users" in wb.sheetnames:
            ws = wb["Users"]
            for row in ws.iter_rows(min_row=2, values_only=True):
                if row[0]:
                    self.create_user(row[0], row[1] or "", row[2] or 0, row[3] or "")

        if "Projects" in wb.sheetnames:
            ws = wb["Projects"]
            for row in ws.iter_rows(min_row=2, values_only=True):
                if row[0]:
                    self.create_project(row[0], row[1] or "", row[2] or "",
                                        row[3] or "", row[4] or "", row[5] or "NEW")

        if "ProjectMembers" in wb.sheetnames:
            ws = wb["ProjectMembers"]
            for row in ws.iter_rows(min_row=2, values_only=True):
                project_id = self._find_id_by_name("project", row[0])
                user_id = self._find_id_by_name("user", row[1])
                if project_id and user_id:
                    self.add_project_member(project_id, user_id)

        if "Tasks" in wb.sheetnames:
            ws = wb["Tasks"]
            for row in ws.iter_rows(min_row=2, values_only=True):
                if not row[1]:
                    continue

                project_id = self._find_id_by_name("project", row[0])
                user_id = self._find_id_by_name("user", row[10])
                self.create_task(project_id, row[1], row[2] or "", row[3] or "",
                                 row[4] or "", row[5] or 0, row[6] or "",
                                 row[7] or 1, row[8] or "NORMAL",
                                 row[9] or "NEW", user_id)

    def create_sample_excel(self, filename):
        wb = openpyxl.Workbook()

        ws = wb.active
        ws.title = "Users"
        ws.append(["name", "work_type", "salary", "availability"])
        ws.append(["Anna", "design", 600, "Mon-Fri"])
        ws.append(["Bohdan", "programming", 700, "remote"])

        ws = wb.create_sheet("Projects")
        ws.append(["name", "start_date", "deadline", "time_branch", "depends_on", "status"])
        ws.append(["Course project", "2026-06-01", "2026-06-25", "main", "", "IN_PROGRESS"])

        ws = wb.create_sheet("ProjectMembers")
        ws.append(["project", "user"])
        ws.append(["Course project", "Anna"])
        ws.append(["Course project", "Bohdan"])

        ws = wb.create_sheet("Tasks")
        ws.append(["project", "task", "type", "time_window", "deadline", "cost",
                   "dependency", "max_people", "priority", "status", "user"])
        ws.append(["Course project", "Create database", "programming", "01.06-05.06",
                   "2026-06-05", 100, "", 1, "HIGH", "DONE", "Bohdan"])
        ws.append(["Course project", "Import Excel", "programming", "06.06-10.06",
                   "2026-06-10", 150, "Create database", 1, "HIGH", "IN_PROGRESS", "Bohdan"])

        wb.save(filename)

    def create_demo(self):
        if self.get_users():
            return

        self.create_user("Anna", "design", 600, "Mon-Fri")
        self.create_user("Bohdan", "programming", 700, "remote")
        self.create_user("Iryna", "testing", 500, "Mon-Wed")

        self.create_project("Course project", "2026-06-01", "2026-06-25", "main", "", "IN_PROGRESS")
        self.create_project("Presentation", "2026-06-10", "2026-06-20", "second", "Course project", "NEW")

        self.add_project_member(1, 1)
        self.add_project_member(1, 2)
        self.add_project_member(2, 1)
        self.add_project_member(2, 3)

        self.create_task(1, "Create database", "programming", "01.06-05.06",
                         "2026-06-05", 100, "", 1, "HIGH", "DONE", 2)
        self.create_task(1, "Import Excel", "programming", "06.06-10.06",
                         "2026-06-10", 150, "Create database", 1, "HIGH", "IN_PROGRESS", 2)
        self.create_task(2, "Prepare report", "documentation", "11.06-18.06",
                         "2026-06-18", 80, "Import Excel", 2, "NORMAL", "NEW", 1)
