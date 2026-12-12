from ports.output_port import TaskRepositoryPort

class MemoryTaskRepository(TaskRepositoryPort):

    def __init__(self):
        self.tasks = []

    def add(self, task):
        self.tasks.append(task)

    def get_all(self):
        return self.tasks

    def get_by_id(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                return task

        return None

    def delete(self, task_id):
        task = self.get_by_id(task_id)

        if task is None:
            return False

        self.tasks.remove(task)
        return True