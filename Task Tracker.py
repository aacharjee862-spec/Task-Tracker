tasks = []
while True:
    print("\nTask Tracker")
    print("1. Add")
    print("2. View")
    print("3. Delete")
    print("4. Exit")
    try:
        user = int(input("Select a task number: "))
    except ValueError:
        print("Please enter a number")
        continue
    if user == 1:
        print("You chose to add a task!")
        task = input("Name task: ")
        tasks.append(task)
    elif user == 2:
        for index, item in enumerate(tasks):
            print(f"{index + 1}. {item}")
    elif user == 3:
        print("You chose to delete task")
        u = input("Which task would you like to delete?: ")
        task = u
        tasks.remove(task)
    elif user == 4:
        break
    else:
        print("Invalid")
        break