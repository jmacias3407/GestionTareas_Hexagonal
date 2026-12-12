from abc import ABC, abstractmethod

class TaskInputPort(ABC):

    @abstractmethod
    def create_task(self, title):
        pass

    @abstractmethod
    def get_all_tasks(self):
        pass

    @abstractmethod
    def update_task(self, task_id):
        pass

    @abstractmethod
    def delete_task(self, task_id):
        pass