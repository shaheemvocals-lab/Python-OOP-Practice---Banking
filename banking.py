class Balance_Exception(Exception):
    pass

class Bank_Account:
    def __init__(self, initial_balance, account_name):
        self.balance = initial_balance
        self.name = account_name
        print(f"\nAccount '{self.name}' created \n Balance : ${self.balance} ")
    def get_balance(self):
        print(f"\n Account {self.name} has a balance of : \n ${self.balance}")
    def deposit(self, amt):
        self.balance += amt
        print("\n ampount deposited successfully")
        self.get_balance()
    def viabletransaction(self, amt):
        if self.balance >= amt:
            return True
        else:
            raise Balance_Exception(
                f"\n Insufficient Balance in the account of '{self.name}' and it only has ${self.balance}")
    
    def withdraw(self, amt):
        try:
            self.viabletransaction(amt)
            print(f"\n your balance is {self.balance}")
            self.balance -=amt
            print("\n The amount has been withdrawn successfully")
            self.get_balance()
        except Balance_Exception as error:
            print(error, "Invalid Transaction")
    def transfer(self, amt, acc):
        try:
            self.viabletransaction(amt)
            self.balance -= amt
            self.withdraw(amt)
            acc.deposit(amt)
            print(f"\n the amount {amt} has been transfererd successfully to {acc.name} \n current balance of {self.name} is {self.balance}")
        except Balance_Exception as error:
            print(error)
            print("Invalid Transaction")
class interest_acc(Bank_Account):
    def deposit(self, amt):
        self.balance = self.balance +(amt*1.05)
        print("\n ampount deposited successfully with interest")
        self.get_balance()
class Savings_account(interest_acc):
    def __init__(self, initial_amt, accname):
        super().__init__(initial_amt, accname)
        self.fee = 5
    def withdraw(self, amount):
        try:
            self.viabletransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            print(f"\n The amount {amount} has been deducted and the balance is : {self.balance}")
            
        except Balance_Exception as error:
            print(f"\n {error}")



