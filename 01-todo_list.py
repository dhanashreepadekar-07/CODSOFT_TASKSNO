tasks = []

def add_task():
    task = str(input("Enter your task: "))
    tasks.append(task)
    print("Task added successfully!")

def view_task():
    if len(tasks)==0:
        print("No tasks to view.")
    else:
        print("Your tasks are:\n")
        for i, task in enumerate(tasks, start=1):
            print(i, "-", task)

def delete_task():
    view_task()
    if len(tasks) > 0:
        try:
            task_number = int(input("Enter a task number to delete: "))

            if 1 <= task_number <= len(tasks):
                deleted_task = tasks.pop(task_number - 1)
                print(deleted_task, "deleted successfully!")
            else:
                print("No such tasks to be deleted.")
        except ValueError:
            print("Enter a valid task number:")

def main():
    while True:
        print("\nTo-Do List Applications")
        print("1. Add task")
        print("2. View task")
        print("3. Delete task")
        print("4. Exit")

        choice = input("Enter your choice:")

        if choice =="1":
            add_task()
        elif choice == "2":
            view_task()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Existing the application...")
            break
        else:
            print("Enter a valid choice between 1-4.")
main()                