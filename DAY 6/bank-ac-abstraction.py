class BankAccount:
    def __init__(self,ac_no,bal):
        self.ac_no=ac_no
        self.bal=bal
        
    def deposite(self,amount):
        self.bal+=amount
    def showBalance(self):
        print("Balance after deposite is:",self.bal)


ac_no=1000
bal=20000
amount=5000
b1=BankAccount(ac_no ,bal)

b1=BankAccount(ac_no,bal)
b1.deposite(amount)
b1.showBalance()