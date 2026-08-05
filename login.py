details ={

}
while True:
    print("1.) Want to save your details")
    print("2.) Want to login")
    print("3.) Exit")

    choice = int(input("Choose option: "))

    if choice == 1:
        username = input("Enter username: ")
        password = (input("Enter password: "))
        details[username] = password
        with open("login_details.txt","a") as f:
            for username, password in details.items():
                f.write(f"{username}, Password: {password} \n")
            print("Login details saved")
    
    elif choice == 2:
        username_1 = input("Username: ")
        password_1 = input("Password: ")
        if username_1 in details:
            if details[username_1]==password_1:
                print("Login Successful")
            else:
                print("Wrong password")
        else:
            print("Username not found")

    elif choice == 3:
        print("loging out")
        print("Goodbye!!")
        break
    
    else:
        print("Invalid choice")
    




