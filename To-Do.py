import os

File_Name="tasks.txt"
if not os.path.exists(File_Name):
    open(File_Name, "w").close()

def load_task():           #to load task
    try:

        with open(File_Name, 'r') as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []
    

def save_task(tasks):        #to save task
    with open(File_Name, 'w') as f:
        for task in tasks:
            f.write(task + '\n')
         

def show_task(tasks):        #to show task
    if not tasks:
        print("No tasks found.")
    else:
        print("your tasks:")
        for i,task in enumerate(tasks,1):
            print(f"{i}. {task}")

def add_task(tasks):   #to add task
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added successfully.")


def remove_task(tasks):
    show_task(tasks)
    try:
        task_num=int(input("enter task number to remove:"))
        removed=tasks.pop(task_num-1)
        print("Task removed successfully."
              f"Removed task: {removed}")
    except (IndexError,ValueError):
        print("Invalid task number.")

def update_task(tasks):
    show_task(tasks)
    try:
        task_num=int(input("enter task number to update:"))
        new_task=input("enter the new task:")
        tasks[task_num-1]=new_task
        print("Task updated successfully.")
    except (IndexError,ValueError):
        print("Invalid task number.")

def main():
    tasks=load_task()

    while True:
        print("\nTo-Do List Menu:")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Update Task")
        print("5. Exit")

        choice=input("Enter your choice (1-5): ")

        if choice=='1':
            show_task(tasks)
        elif choice=='2':
            add_task(tasks)
            save_task(tasks)
        elif choice=='3':
            remove_task(tasks)
            save_task(tasks)
        elif choice=='4':
            update_task(tasks)
            save_task(tasks)
        elif choice=='5':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__=="__main__":
    main()