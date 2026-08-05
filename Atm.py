#ATM System


class Atm:
    def __init__(self,name,account_no,pin):
        self.name = name
        self.account_no = account_no
        self.pin = pin
        self.balance = 0
    
    def deposit(self,amount):
        pin = int(input("Enter pin:"))
        if pin == self.pin:
            if amount>0:
                self.balance += amount
                print("Money deposited")
            else:
                print("Deposit valid amount")
        else:
            print("Incorrect PIN")
    
    def withdraw(self,amount):
        pin = int(input("Enter pin:"))
        if pin == self.pin:
            if amount>self.balance:
                print("Insufficient balance")
            elif amount<=0:
                print("Enter valid amount")
            else:
                self.balance-=amount
                print("Amount withdrawn successfully🎉")
                print("Remaining balance:",self.balance)
        else:
            print("Incorrect PIN")
    
    def balance_check(self):
        print("Remaining balance:",self.balance)
    
    def save_bal(self):
        with open("ATM.txt","a") as f:
            f.write(f"hiii {self.name} you have {self.balance} in your account\n")
            print("Data Saved!!")

a1 = Atm("Ashmit",12345678,188118)
a1.deposit(10000)
a1.balance_check()
a1.withdraw(2000)
a1.save_bal()

        

