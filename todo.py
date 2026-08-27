tasks = []
while True:
    print("\n1. Add  2. Remove  3. Show  4. Exit")
    choice = input("Choice: ")
    if choice == "1":
        tasks.append(input("Task: "))
    elif choice == "2":
        item = input("Task to remove: ")
        if item in tasks:
            tasks.remove(item)
    elif choice == "3":
        for t in tasks:
            print("-", t)
    elif choice == "4":
        break
