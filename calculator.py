#Calculator App

def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return(a/b)

try:
    a = int(input("Enter number: "))
    b = int(input("Enter number: "))

    oper = input("Enter what you want to perform with these numbers: ").lower()


    if oper == "+":
        print("Sum of numbers is: ",add(a,b))
    elif oper == "-":
        print("Difference between numbers is: ",subtract(a,b))
    elif oper == "*":
        print("Multiplication of numbers is: ",multiply(a,b))
    elif oper == "/":
        if b==0:
            print("Cannot divide by 0")
        else:
            print("Division of numbers is: ",divide(a,b))
    else:
        print("Invalid operator!!")
except ValueError:
    print("Please enter numbers only")