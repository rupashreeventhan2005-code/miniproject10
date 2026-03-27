class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if amount>0:
            self.__balance+= amount
            print("Amount Deposited:",amount)
        else:
            print("Invalid amount")
        
    def withdraw(self,amount):
        if amount<= self.__balance:
            self.__balance -= amount
            print("Amount Withdrawn:",amount)
        else:
            print("Insufficient Balance")

class ATM(BankAccount):
    def show_details(self):
        print("\n------Account Details-----")
        print("Name:",self.name)
        print("Balance:",self.get_balance())

acc=ATM("V.Rupashree",1000)

acc.show_details()
acc.deposit(500)
acc.withdraw(300)
acc.show_details()