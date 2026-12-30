class BankAccount:
    def __init__(self,account_number,account_holder,balance):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        print(f"Amount: {amount} deposited Successfully \n Remaining Balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter amount > 1")
        elif amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance -= amount
            print(f"Amount: {amount} withdrawn successfully \n Remaining balance: {self.balance}")
        
    def display(self):
        print("Account number: ",self.account_number)
        print("Account holder: ",self.account_holder)
        print("Initial balance: ",self.balance)

a_no = int(input("Enter the acc no: "))
a_hlr = input("Enter the Account holder name: ")
bal = int(input("Enter the initial balance: "))

acc1 = BankAccount(a_no, a_hlr, bal)


opr=int(input("Choose the operation to perform: 1.Deposit \n 2.Withdraw \n 3.Display Balance \n"))
if opr == 1:
    dep=int(input("Enter amount to deposit: "))
    acc1.deposit(dep)
elif opr == 2:
    wit=int(input("Enter the amount to withdraw: "))
    acc1.withdraw(wit)
elif opr == 3:
    acc1.display()
else:
    print("Enter a valid operation")

