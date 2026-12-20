def todo():
    print("____WELCOME TO MY TO-DO LIST APP_____")
    tasks = []
    comp_tasks = []

    n = int(input("Enter the number of tasks you want to add = "))

    for i in range (1, n + 1):
        task = input(f"Enter your task{i} = ")
        tasks.append(task)
    print (f"Your tasks are = \n{tasks}")

    while True :
        a = int(input("Enter\n 1 - add\n 2 - delete\n 3 - update\n 4 - view\n 5 - completed\n 6- stop/end the program\n"))

        if a == 1:
            new_t = input("Enter the new task = ")
            tasks.append(new_t)
            print(f"Task {new_t} has been added.")

        elif a == 2:
            del_t = input("Enter the task you want to delete = ")
            if del_t in tasks:
                tasks.remove(del_t)
                print("Your tasks have been updated")
            else:
                print("Task not there")

        elif a == 3:
            up_t = input("Enter new task = ")
            old_t = input("Enter old task = ")
            if old_t in tasks:
                ind = tasks.index(old_t)
                tasks[ind] = up_t
                print("Your tasks have been updated")
            else:
                print("Task not found")

        elif a == 4:
            print(f"Your tasks for the day are \n{tasks}")
            print(f"\nYour completed tasks are \n {comp_tasks}")

        elif a == 5:
            comp_t = input("Enter the completed task = ")
            if comp_t in tasks:
                comp_tasks.append(comp_t)
                tasks.remove(comp_t)
                print("Your tasks have been updated")
                
            else:
                print("The task not there")

        elif a == 6:
            print("End of program")
            break

        else :
            print("Incorrect choice try again")

todo()