class Task:
    def __init__(self, id: int, description: str, done: bool=False):
        self.id = id
        self.description = description
        self.done = done

    def mark_done(self):
        self.done = True


class TaskManager:
    def __init__(self):
        self.tasks: list[Task] = []
        self._next_id = 1

    def add_task(self, description: str):
        task = Task(self._next_id, description)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self):
        return self.tasks

    def get_task(self, id: int):
        for t in self.tasks:
            if t.id == id:
                return t
        return None

    def delete_task(self, id: int):
        self.tasks = [t for t in self.tasks if t.id != id]
