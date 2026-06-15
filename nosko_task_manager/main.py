# main.py
# Головний модуль запуску WSGI web-сервера.

from application import TaskApplication


URN = "task_manager.db"
application = TaskApplication(URN)


if __name__ == "__main__":
    from wsgiref.simple_server import make_server

    print("=== Local WSGI webserver ===")
    print("Open: http://localhost:8051/")
    httpd = make_server("localhost", 8051, application)
    httpd.serve_forever()
