class ConsoleAdapter:

    def __init__(self, task_service):
        self.task_service = task_service

    def run(self):
        while True:
            print("\n===== GESTIÓN DE TAREAS =====")
            print("1. Registrar tarea")
            print("2. Consultar tareas")
            print("3. Cambiar estado de tarea")
            print("4. Eliminar tarea")
            print("5. Salir")

            option = input("Seleccione una opción: ")

            if option == "1":
                title = input("Ingrese el nombre de la tarea: ")

                if self.task_service.create_task(title):
                    print("Tarea registrada correctamente.")
                else:
                    print("El nombre no puede estar vacío.")

            elif option == "2":
                tasks = self.task_service.get_all_tasks()

                if not tasks:
                    print("No hay tareas registradas.")
                else:
                    for task in tasks:
                        print(
                            f"ID: {task.id} | "
                            f"Tarea: {task.title} | "
                            f"Estado: {task.status}"
                        )

            elif option == "3":
                self.change_status()

            elif option == "4":
                self.delete_task()

            elif option == "5":
                print("Hasta pronto.")
                break

            else:
                print("Opción no válida.")

    def change_status(self):
        task_id = self.get_valid_id()

        if task_id is None:
            return

        if self.task_service.update_task(task_id):
            print("Estado actualizado correctamente.")
        else:
            print("No se encontró la tarea.")

    def delete_task(self):
        task_id = self.get_valid_id()

        if task_id is None:
            return

        if self.task_service.delete_task(task_id):
            print("Tarea eliminada correctamente.")
        else:
            print("No se encontró la tarea.")

    def get_valid_id(self):
        try:
            return int(input("Ingrese el ID de la tarea: "))
        except ValueError:
            print("Debe ingresar un ID numérico.")
            return None