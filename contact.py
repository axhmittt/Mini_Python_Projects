# Contact Book
Contact_dict={

}

while True:
    print("------Contact Book------")
    print("1.) Add Contact")
    print("2.) Search Contact")
    print("3.) Delete Contact")
    print("4.) View Contacts")
    print("5.) Exit")

    choice = int(input("Choose Option: "))

    if choice == 1:
        name = input("Enter name of person you want to add: ").lower()
        contact = input(f"Enter {name}'s number: ")
        Contact_dict[name]=contact
        print("Contact details added")
    
    elif choice == 2:
        search = input("Enter name for search contact: ").lower()
        if name in Contact_dict:
            print(name,",Mob: ",contact)
        else:
            print("No contact saved from this name!")
    
    elif choice == 3:
        del_contact = input("Enter name you want to delete contact: ").lower
        if name in Contact_dict:
            del Contact_dict[name]
            print("Contact deleted")
    
    elif choice == 4:
        print("Your contacts are: \n")
        print(Contact_dict)

    elif choice == 5:
        print("GoodBye!!!")
        break

    else:
        print("Choose valid options!")