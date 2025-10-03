class Task:
    def __init__(self, title: str):
        self.title = title
        self.done = False

    def mark_done(self):
        self.done = True

    def __str__(self):
        status = "Done" if self.done else "Pending"
        return f"{self.title} ({status})"

class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, title: str):
        t = Task(title)
        self.tasks.append(t)
        print(f"Adding task: {title}")

    def mark_done(self, title: str):
        for t in self.tasks:
            if t.title.lower() == title.lower():
                t.mark_done()
                print(f'Marking "{t.title}" as done')
                return True
        print(f'Task "{title}" not found.')
        return False

    def show_pending(self):
        print("\nPending tasks:")
        for t in self.tasks:
            if not t.done:
                print(f"- {t.title}")

todo = TodoList()
todo.add_task("Wash clothes")
todo.add_task("Study")
todo.add_task("Buy food")
todo.mark_done("Wash clothes")
todo.show_pending()