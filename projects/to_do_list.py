import json
import os

FILE_NAME = "task.json"
tasks = []

if os.path.exists(FILE_NAME):
    with open(FILE_NAME,'r') as file:
        try:
            tasks=json.load(file)
        except json.JSONDecodeError:
            tasks = []


def save_task():
    with open(FILE_NAME,'w')as file:
        json.dump(tasks,file,indent=4)

def show_tasks():
    print("\n your tasks:")
    for i, t in enumerate(tasks, 1):
        print(f"{i} {t}")

while True:
    print("\n1. Add 2. View 3. Delete 4. Exit")
    choice= input("choose :")

    if choice=="1":
        task=input("Enter task : ")
        tasks.append(task)
        print("Task Added")
    
    elif choice=="2":
        show_tasks()
    
    elif choice=="3":
        show_tasks()
        idx=int(input("enter task number to delete : "))
        if  1<=idx<=len(tasks):
            tasks.pop(idx-1)
            print("Task is Deleted")

    elif choice=="4":
        print("GoodBye")
        break
    else:
        print("Invalid choice")