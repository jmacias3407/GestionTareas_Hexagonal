from application.task_service import TaskService
from adapters.memory_repository import MemoryTaskRepository
from adapters.console_adapter import ConsoleAdapter


def main():
    repository = MemoryTaskRepository()
    service = TaskService(repository)
    console = ConsoleAdapter(service)

    console.run()


if __name__ == "__main__":
    main()