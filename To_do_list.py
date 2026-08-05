# To Do List
list_do = []
while True:
    print("===== TO DO LIST =====")
    print("1.) Add Task")
    print("2.) Delete Task")
    print("3.) View all Tasks to do")
    print("4.) Save Tasks")
    print("5.) Exit")

    choice = int(input("Choose the option: "))

    if choice == 1:
        task = input("Enter your today's task☺️ : ").lower()
        list_do.append(task)
        print("Task Added successfully!")
    
    elif choice == 2:
        del_task = input("Enter task you want to delete: ").lower()
        if del_task in task:
            task.remove(del_task)
            print("Task deleted successfully")
        else:
            print("Task not found")
    
    elif choice == 3:
        if len(task)==0:
            print("No task found")
        else:
            print("\nYour tasks:")
            for tas in task:
                print("-",task)
    
    elif choice == 4:
        with open("Tasks_to_do.txt", "w") as f:
            for items in list_do:
                f.write(items + "\n")
        print("Saved Successfully🎉")

    elif choice == 5:
        print("GoodBye!")
        break
    
    else:
        print("Invalid choice")