# Simple To-Do List Project

class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({
            "task": task,
            "completed": False
        })
        print(f"Task added: {task}")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks yet!")
            return

        print("\n" + "=" * 40)
        print("             YOUR TASKS")
        print("=" * 40)
        for i, item in enumerate(self.tasks, 1):
            status = "Done" if item["completed"] else "Pending"
            print(f"{i}. {item['task']} [{status}]")
        print("=" * 40)

    def mark_complete(self, task_number):
        if 0 < task_number <= len(self.tasks):
            self.tasks[task_number - 1]["completed"] = True
            print(f"Task marked as complete: {self.tasks[task_number - 1]['task']}")
        else:
            print("Invalid task number!")

    def delete_task(self, task_number):
        if 0 < task_number <= len(self.tasks):
            deleted_task = self.tasks.pop(task_number - 1)
            print(f"Task deleted: {deleted_task['task']}")
        else:
            print("Invalid task number!")

    def get_completed_tasks(self):
        completed = [task for task in self.tasks if task["completed"]]
        return len(completed)

    def get_total_tasks(self):
        return len(self.tasks)

def main():
    todo = TodoList()
    print("=" * 40)
    print("     SIMPLE TO-DO LIST")
    print("=" * 40)

    while True:
        print("\nOptions:")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark task as complete")
        print("4. Delete a task")
        print("5. Show statistics")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == '1':
            task = input("Enter the task: ").strip()
            if task:
                todo.add_task(task)
            else:
                print("Task cannot be empty!")

        elif choice == '2':
            todo.view_tasks()

        elif choice == '3':
            todo.view_tasks()
            try:
                task_num = int(input("Enter task number to mark complete: "))
                todo.mark_complete(task_num)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == '4':
            todo.view_tasks()
            try:
                task_num = int(input("Enter task number to delete: "))
                todo.delete_task(task_num)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == '5':
            total = todo.get_total_tasks()
            completed = todo.get_completed_tasks()
            pending = total - completed
            print(f"\nStatistics:")
            print(f"Total tasks: {total}")
            print(f"Completed: {completed}")
            print(f"Pending: {pending}")

        elif choice == '6':
            print("Thank you for using To-Do List. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-6.")

if __name__ == "__main__":
    main()
