expense_dict = {

}
total = 0
while True:
    print("--------Expense Tracker--------")
    print("1.) Add your expenses")
    print("2.) Want to see your total expense")
    print("3.) Where you spent most")
    print("4.) Exit")

    choice = int(input("Choose one option: "))

    if choice == 1:
        name = input("Where you spent: ").lower()
        expense = float(input(f"How much you spent on {name}: "))

        expense_dict[name]=expense
    
    elif choice == 2:
        print("---Your total expense is---")
        total = sum(expense_dict.values())
        for name,expense in expense_dict.items():
            print(f"{name}:{expense}")
        print("-----------------")
        print(f"Total: {total}")

    elif choice == 3:
        highest = max(expense_dict, key=expense_dict.get)
        print(f"You spent most on {highest}: {expense_dict[highest]}")
    
    elif choice == 4:
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
