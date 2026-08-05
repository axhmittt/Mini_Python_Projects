books ={
    "harry potter": {
        "copies": 2,
        "author":"j.k Rowling"
    },
    "atomic habits":{
        "copies": 2,
        "author": "poison tenguria"
    },
    "bhaag milkha bhaag": {
        "copies": 2,
        "author": "milkha singh"
    }
}
while True:
    print("LIBRARY MANAGEMENT SYSTEM")
    print("1.) Add Book")
    print("2.) See all books")
    print("3.) Search Book")
    print("4.) Issue Book")
    print("5.) Return Book")
    print("6.) Exit")

    choice = int(input("Choose option: "))

    if choice == 1:
        name = input("Enter name of book: ").lower()
        copies = int(input('Enter number of books you want to add: '))
        author = input("Enter the name of the author: ").lower()

        books[name]={
            "copies": copies,
            "author": author
        }
    elif choice == 2: 
        print("In our library we have:")
        for book, details in books.items():
            print(f"Book: {book}")
            print(f"Author: {details['author']}")
            print(f"Copies available: {details['copies']}")
            print("-"*20)
    
    elif choice == 3:
        search = input("Enter the name of book: ").lower()
        for book, details in books.items():
            if search in books:
                details = books[search]
                if details['copies']>0:
                    print(f"Book: {book}, ---> Available")
                else:
                    print(f"Book: {book}, ---> Not Available")
            else:
                print("Book not found")
    
    elif choice == 4:
        name = input("Enter name of book you want to issue: ").lower()
        if name in book:
            if books[name]['copies']>0:
                print("Book issues successfully!")
                books[name]['copies']-=1
            else:
                print("All copies are issued")
        else:
            print("Book not found")

    elif choice == 5:
        name = input("Enter name of book you want to return: ").lower()
        if name in books:
            books[name]['copies']+=1
            print("Thank you for returning the book")
        else:
            print("Book not found")
    
    elif choice == 6:
        print("See you byeee")
        break

    else:
        print("Choose valid option")




    