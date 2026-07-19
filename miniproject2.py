# ===================== INITIAL DATA =====================

task_list = [
    "Prepare monthly sales report",
    "Reply to client emails",
    "Fix server downtime issue",
    "Update company website"
]

status_list = [
    "Pending",
    "In Progress",
    "Completed",
    "Pending"
]

user_list = [
    "Rahul (Sales)",
    "Amit (IT Support)",
    "Priya (Web Team)"
]

completed_list = [
    "Fix server downtime issue"
]

# ===================== MAIN MENU =====================

while True:

    print("\n========== OFFICE TASK MANAGEMENT SYSTEM ==========")
    print("1. Manager Section")
    print("2. Employee Section")
    print("3. Exit")

    main_choice = input("Enter your choice (1-3): ")

    
                 ## MANAGER SECTION
    # ==================================================

    if main_choice == "1":

        admin_username = "admin"
        admin_password = "1234"

        print("\n========== ADMIN LOGIN ==========")

        username = input("Enter Username : ")
        password = input("Enter Password : ")

        if username == admin_username and password == admin_password:

            print("\nLogin Successful!")

            while True:

                print("\n========== MANAGER SECTION ==========")
                print("1. Assign Task")
                print("2. Update Task")
                print("3. Delete Task")
                print("4. View All Tasks")
                print("5. View Employees")
                print("6. Exit")

                manager_choice = input("Enter your choice (1-6): ")

                # Assign Task
                if manager_choice == "1":

                    task = input("Enter New Task : ")

                    task_list.append(task)
                    status_list.append("Pending")

                    print("Task Assigned Successfully.")

                # Update Task
                elif manager_choice == "2":

                    print("\n----- TASK LIST -----")

                    for i in range(len(task_list)):
                        print(i + 1, ".", task_list[i], "-", status_list[i])

                    index = int(input("Enter Task Number : ")) - 1

                    if 0 <= index < len(task_list):

                        new_task = input("Enter Updated Task : ")

                        task_list[index] = new_task

                        print("Task Updated Successfully.")

                    else:

                        print("Invalid Task Number.")

                # Delete Task
                elif manager_choice == "3":

                    print("\n----- TASK LIST -----")

                    for i in range(len(task_list)):
                        print(i + 1, ".", task_list[i], "-", status_list[i])

                    index = int(input("Enter Task Number : ")) - 1

                    if 0 <= index < len(task_list):

                        removed = task_list.pop(index)
                        status_list.pop(index)

                        print(removed, "Deleted Successfully.")

                    else:

                        print("Invalid Task Number.")

                # View Tasks
                elif manager_choice == "4":

                    print("\n----- ALL TASKS -----")

                    if len(task_list) == 0:

                        print("No Tasks Available.")

                    else:

                        for i in range(len(task_list)):
                            print(i + 1, ".", task_list[i], "-", status_list[i])

                # View Employees
                elif manager_choice == "5":

                    print("\n----- EMPLOYEE LIST -----")

                    for i in range(len(user_list)):
                        print(i + 1, ".", user_list[i])

                # Exit
                elif manager_choice == "6":

                    print("Returning to Main Menu...")
                    break

                else:

                    print("Invalid Choice.")

        else:

            print("Invalid Username or Password.")

    # ==================================================
    #              EMPLOYEE SECTION
    # ==================================================

    elif main_choice == "2":

        while True:

            print("\n========== EMPLOYEE SECTION ==========")
            print("1. View My Tasks")
            print("2. Add Task")
            print("3. Update My Task")
            print("4. Delete My Task")
            print("5. Mark Task Complete")
            print("6. Exit")

            emp_choice = input("Enter your choice (1-6): ")

            # View Tasks
            if emp_choice == "1":

                print("\n----- MY TASKS -----")

                if len(task_list) == 0:

                    print("No Tasks Available.")

                else:

                    for i in range(len(task_list)):
                        print(i + 1, ".", task_list[i], "-", status_list[i])

            # Add Task
            elif emp_choice == "2":

                task = input("Enter New Task : ")

                task_list.append(task)
                status_list.append("Pending")

                print("Task Added Successfully.")

            # Update Task
            elif emp_choice == "3":

                print("\n----- MY TASKS -----")

                for i in range(len(task_list)):
                    print(i + 1, ".", task_list[i], "-", status_list[i])

                index = int(input("Enter Task Number : ")) - 1

                if 0 <= index < len(task_list):

                    new_task = input("Enter Updated Task : ")

                    task_list[index] = new_task

                    print("Task Updated Successfully.")

                else:

                    print("Invalid Task Number.")

            # Delete Task
            elif emp_choice == "4":

                print("\n----- MY TASKS -----")

                for i in range(len(task_list)):
                    print(i + 1, ".", task_list[i], "-", status_list[i])

                index = int(input("Enter Task Number : ")) - 1

                if 0 <= index < len(task_list):

                    removed = task_list.pop(index)
                    status_list.pop(index)

                    print(removed, "Deleted Successfully.")

                else:

                    print("Invalid Task Number.")

            # Mark Complete
            elif emp_choice == "5":

                print("\n----- MY TASKS -----")

                for i in range(len(task_list)):
                    print(i + 1, ".", task_list[i], "-", status_list[i])

                index = int(input("Enter Task Number : ")) - 1

                if 0 <= index < len(task_list):

                    status_list[index] = "Completed"

                    if task_list[index] not in completed_list:
                        completed_list.append(task_list[index])

                    print("Task Completed Successfully.")

                else:

                    print("Invalid Task Number.")

            # Exit
            elif emp_choice == "6":

                print("Returning to Main Menu...")
                break

            else:

                print("Invalid Choice.")

    # ==================================================
    #                   EXIT
    # ==================================================

    elif main_choice == "3":

        print("\nThank You for Using Office Task Management System.")
        break

    else:

        print("Invalid Choice. Please Try Again.")
