from domain.task import Task
from ports.input_port import TaskInputPort

class TaskService(TaskInputPort):

    def __init__(self, repository):
        self.repository = repository
        self.next_id = 1

    def create_task(self, title):
        if not title.strip():
            return False

        task = Task(self.next_id, title)
        self.repository.add(task)
        self.next_id += 1

        return True

    def get_all_tasks(self):
        return self.repository.get_all()

    def update_task(self, task_id):
        task = self.repository.get_by_id(task_id)

        if task is None:
            return False

        task.toggle_status()
        return True

    def delete_task(self, task_id):
        return self.repository.delete(task_id)