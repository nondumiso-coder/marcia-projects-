# To do _list.py
class todolist:
    def _init_(self):
        self.tasks = []

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            print("Tasks:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")

    def add_task(self):
        task = input("Enter a new task: ")
        self.tasks.append(task)
        print(f"Task '{task}' added successfully.")

    def remove_task(self):
        self.view_tasks()
        try:
            task_num = int(input("Enter the task number to remove: "))
            if 1 <= task_num <= len(self.tasks):
                removed_task = self.tasks.pop(task_num - 1)
                print(f"Task '{removed_task}' removed successfully.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    def edit_task(self):
        self.view_tasks()
    Try