# test_task_manager.py
# Unit-тести для системи управління завданнями.

import os
import tempfile
import unittest
import openpyxl

from db_io import TaskDB, TaskCollection


class TestTaskManager(unittest.TestCase):
    def setUp(self):
        fd, self.db_name = tempfile.mkstemp(suffix=".db")
        os.close(fd)

        db = TaskDB(self.db_name)
        self.tc = TaskCollection(db)
        self.tc.create_tables()

    def tearDown(self):
        if os.path.exists(self.db_name):
            os.remove(self.db_name)

    def test_create_user_project_task_member(self):
        self.tc.create_user("Anna", "design", 600, "Mon-Fri")
        self.tc.create_project("Project 1", "2026-06-01", "2026-06-20", "main", "", "NEW")
        self.tc.add_project_member(1, 1)
        self.tc.create_task(1, "Task 1", "design", "01.06-05.06",
                            "2026-06-05", 100, "", 1, "HIGH", "NEW", 1)

        tasks = self.tc.get_tasks()
        members = self.tc.get_project_members()

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["name"], "Task 1")
        self.assertEqual(tasks[0]["user_name"], "Anna")
        self.assertEqual(len(members), 1)

    def test_search_by_status(self):
        self.tc.create_user("Bohdan", "programming", 700, "remote")
        self.tc.create_project("Project 1", "2026-06-01", "2026-06-20", "main", "", "NEW")
        self.tc.create_task(1, "Task 1", "programming", "",
                            "2026-06-05", 100, "", 1, "HIGH", "DONE", 1)
        self.tc.create_task(1, "Task 2", "programming", "",
                            "2026-06-10", 100, "", 1, "LOW", "NEW", 1)

        tasks = self.tc.search_tasks("DONE", "", "", 0)

        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["status"], "DONE")

    def test_user_tasks_and_progress(self):
        self.tc.create_user("Anna", "design", 600, "Mon-Fri")
        self.tc.create_project("Project 1", "2026-06-01", "2026-06-20", "main", "", "NEW")
        self.tc.create_task(1, "Task 1", "", "", "2026-06-05",
                            0, "", 1, "NORMAL", "DONE", 1)
        self.tc.create_task(1, "Task 2", "", "", "2026-06-06",
                            0, "", 1, "NORMAL", "NEW", 1)

        tasks = self.tc.get_user_tasks(1)
        progress = self.tc.get_progress()

        self.assertEqual(len(tasks), 2)
        self.assertEqual(progress[0]["progress"], 50.0)

    def test_excel_export_with_chart(self):
        self.tc.create_demo()
        filename = self.db_name + ".xlsx"

        self.tc.export_excel(filename)

        self.assertTrue(os.path.exists(filename))
        wb = openpyxl.load_workbook(filename)
        self.assertIn("Statistics", wb.sheetnames)
        self.assertGreater(len(wb["Statistics"]._charts), 0)

        os.remove(filename)

    def test_excel_import(self):
        filename = self.db_name + "_import.xlsx"
        self.tc.create_sample_excel(filename)
        self.tc.import_excel(filename)

        tasks = self.tc.get_tasks()
        users = self.tc.get_users()
        projects = self.tc.get_projects()

        self.assertGreaterEqual(len(tasks), 2)
        self.assertGreaterEqual(len(users), 2)
        self.assertGreaterEqual(len(projects), 1)

        os.remove(filename)


if __name__ == "__main__":
    unittest.main()
