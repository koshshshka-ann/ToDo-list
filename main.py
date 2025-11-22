import uuid
from datetime import datetime, date


class Task:
    """Класс отдельной задачи"""

    def __init__(self, name, description, due_date):
        self._task_id = str(uuid.uuid4())[:8]  # Уникальный ID
        self._task_name = name
        self._description = description
        self._due_date = due_date
        self._status = "To Do"
        self._created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_task_info(self):
        """Отобразить информацию о задаче"""
        return f"Задача: {self._task_name}\nОписание: {self._description}\nСрок: {self._due_date}\nСтатус: {self._status}\nID: {self._task_id}"

    def change_status(self, new_status):
        """Поменять статус задачи"""
        valid_statuses = ["To Do", "In Progress", "Done", "Overdue"]
        if new_status in valid_statuses:
            self._status = new_status
            return f"Статус изменен на: {new_status}"
        else:
            return "Неверный статус"

    def set_name(self, new_name):
        """Поменять название"""
        self._task_name = new_name

    def set_description(self, new_description):
        """Изменить описание"""
        self._description = new_description

    def set_due_date(self, new_date):
        """Изменить срок выполнения"""
        self._due_date = new_date

    def check_if_overdue(self):
        """Проверка сроков, перевод в статус 'просрочено'"""
        if self._due_date and date.today().isoformat() > self._due_date and self._status != "Done":
            self._status = "Overdue"
            return True
        return False

    def __str__(self):
        return f"{self._task_name} ({self._status})"


class Project:
    """Класс проекта/категории для группировки задач"""

    def __init__(self, project_name):
        self._project_id = str(uuid.uuid4())[:8]
        self._project_name = project_name
        self._tasks = []
        self._created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def add_task(self, task):
        """Добавить задачу в проект"""
        if task not in self._tasks:
            self._tasks.append(task)
            return f"Задача '{task._task_name}' добавлена в проект '{self._project_name}'"
        return "Задача уже в проекте"

    def remove_task(self, task):
        """Удалить задачу из проекта"""
        if task in self._tasks:
            self._tasks.remove(task)
            return f"Задача '{task._task_name}' удалена из проекта"
        return "Задача не найдена в проекте"

    def get_tasks(self):
        """Получить все задачи проекта"""
        return self._tasks

    def get_project_info(self):
        """Информация о проекте"""
        task_count = len(self._tasks)
        return f"Проект: {self._project_name}\nID: {self._project_id}\nЗадач: {task_count}\nСоздан: {self._created_date}"

    def change_name(self, new_name):
        """Изменить название проекта"""
        self._project_name = new_name

    def get_tasks_by_status(self, status):
        """Фильтрация задач по статусу"""
        return [task for task in self._tasks if task._status == status]

    def __str__(self):
        return f"Проект: {self._project_name} ({len(self._tasks)} задач)"


class User:
    """Класс Пользователя, работающего с Приложением"""

    def __init__(self, user_name, user_email):
        self._user_id = str(uuid.uuid4())[:8]
        self._user_name = user_name
        self._user_email = user_email
        self._projects = []
        self._inbox_tasks = []

    def get_user_name(self):
        """Отобразить имя пользователя"""
        return self._user_name

    def get_user_email(self):
        """Отобразить электронную почту пользователя"""
        return self._user_email

    def get_user_info(self):
        """Отобразить сведения о пользователе"""
        projects_count = len(self._projects)
        inbox_count = len(self._inbox_tasks)
        return f"Пользователь: {self._user_name}\nEmail: {self._user_email}\nID: {self._user_id}\nПроектов: {projects_count}\nЗадач в Inbox: {inbox_count}"

    def create_project(self, project_name):
        """Создать новый проект"""
        project = Project(project_name)
        self._projects.append(project)
        return project

    def get_projects(self):
        """Получить список всех проектов пользователя"""
        return self._projects

    def set_user_name(self, new_name):
        """Изменить имя пользователя"""
        self._user_name = new_name

    def set_user_email(self, new_email):
        """Изменить электронную почту"""
        self._user_email = new_email

    def create_task(self, name, description, due_date):
        """Создать задачу в 'Inbox'"""
        task = Task(name, description, due_date)
        self._inbox_tasks.append(task)
        return task

    def get_inbox_tasks(self):
        """Получить задачи без проекта"""
        return self._inbox_tasks

    def move_task_to_project(self, task, project):
        """Переместить задачу из inbox в проект"""
        if task in self._inbox_tasks:
            self._inbox_tasks.remove(task)
            project.add_task(task)
            return f"Задача '{task._task_name}' перемещена в проект '{project._project_name}'"
        return "Задача не найдена в Inbox"

    def __str__(self):
        return f"Пользователь: {self._user_name} ({self._user_email})"


# Демонстрация работы системы
if __name__ == "__main__":
    print("=== ДЕМОНСТРАЦИЯ СИСТЕМЫ УПРАВЛЕНИЯ ЗАДАЧАМИ ===\n")

    # 1. Создаем пользователя
    user = User("Анна Иванова", "anna@example.com")
    print("1. Создан пользователь:")
    print(user.get_user_info())
    print()

    # 2. Создаем быстрые задачи в Inbox
    print("2. Создаем задачи в Inbox:")
    task1 = user.create_task("Купить молоко", "Вечером по дороге домой", "2024-12-20")
    task2 = user.create_task("Позвонить маме", "Обсудить планы на выходные", "2024-12-18")
    print(f"Созданы задачи: {task1._task_name}, {task2._task_name}")
    print(f"Задач в Inbox: {len(user.get_inbox_tasks())}")
    print()

    # 3. Создаем проекты
    print("3. Создаем проекты:")
    work_project = user.create_project("Рабочие задачи")
    personal_project = user.create_project("Личные дела")
    print(f"Созданы проекты: {work_project._project_name}, {personal_project._project_name}")
    print()

    # 4. Создаем задачи напрямую в проектах
    print("4. Создаем задачи в проектах:")
    work_task = Task("Написать отчет", "Квартальный отчет для руководства", "2024-12-25")
    work_project.add_task(work_task)
    personal_task = Task("Записаться к врачу", "Ежегодный осмотр", "2024-12-22")
    personal_project.add_task(personal_task)
    print(f"В проекте '{work_project._project_name}': {len(work_project.get_tasks())} задач")
    print(f"В проекте '{personal_project._project_name}': {len(personal_project.get_tasks())} задач")
    print()

    # 5. Перемещаем задачу из Inbox в проект
    print("5. Перемещаем задачу из Inbox в проект:")
    result = user.move_task_to_project(task1, personal_project)
    print(result)
    print(f"Задач в Inbox после перемещения: {len(user.get_inbox_tasks())}")
    print(f"Задач в проекте '{personal_project._project_name}': {len(personal_project.get_tasks())}")
    print()

    # 6. Работа со статусами задач
    print("6. Изменяем статусы задач:")
    print(work_task.change_status("In Progress"))
    print(personal_task.change_status("Done"))
    print()

    # 7. Показываем информацию о задачах
    print("7. Информация о задачах:")
    print("--- Inbox задачи ---")
    for task in user.get_inbox_tasks():
        print(f"  - {task}")

    print("\n--- Рабочие задачи ---")
    for task in work_project.get_tasks():
        print(f"  - {task}")
        print(f"    {task.get_task_info()}")

    print("\n--- Личные задачи ---")
    for task in personal_project.get_tasks():
        print(f"  - {task}")

    # 8. Фильтрация задач по статусу
    print("\n8. Фильтрация задач по статусу:")
    done_tasks = personal_project.get_tasks_by_status("Done")
    print(f"Выполненные задачи в '{personal_project._project_name}': {len(done_tasks)}")

    # 9. Общая статистика
    print("\n9. Общая статистика пользователя:")
    print(user.get_user_info())
