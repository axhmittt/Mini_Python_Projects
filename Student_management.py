#Student Management System
Students_data ={

}
while True:
    print("----------STUDENT MANAGEMENT SYSTEM----------")
    print("1.) Add new Student")
    print("2.) View all Students")
    print("3.) Search Student")
    print("4.) Delete Student")
    print("5.) Save Student's Data")
    print("6.) Exit")

    choice = int(input("Choose the option(from 1 to 6):"))

    if choice == 1:
        Student_name = input("Enter the name of student: ").lower()
        Student_age = int(input("Enter age:"))

        Students_data[Student_name] = Student_age
        print("Student added Successfully🎉")

    elif choice == 2:
        if Students_data:
            print(Students_data)
        else:
            print("Nothing to show")
            
    
    elif choice == 3:
        Student_name = input("Enter the name of student you want to search: ").lower()
        if Student_name in Students_data:
            print(Student_name,"Age:",Students_data[Student_name])
        else:
            print("Student not found")
    
    elif choice == 4:
        Student_name = input("Enter name of student you want to delete: ").lower()
        if Student_name in Students_data:
            del Students_data[Student_name]
            print("Student data is  deleted")
        else:
            print("Student not found")
    
    elif choice == 5:
        with open ("Student_portfolio.txt","a") as f:
            for Student_name, Student_age in Students_data.items():
                f.write(f"{Student_name}, Age: ,{Student_age}\n")
        print("Students data saved successfully")
    
    elif choice == 6:
        print("GoodBye!")
        break

    else:
        print("Choose appropriate option")


