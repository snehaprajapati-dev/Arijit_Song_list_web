class account:
    def __init__(self):
        self.acc_no=1929
        self.name="Shrish"
        self.balance=999999999999

    def deposite(self,ammount):
        self.balance=self.balance+ammount
        print("ammont is:",self.balance)
    
    def withdraw(self,amt):
        if(amt>self.balance):
            print("Amount should be less then balance")
        else:
            self.balance=self.balance-amt
            print("ammont is:",self.balance)
    
    def show_detail(self):
        print("account holdar name is:",self.name)
        print("account number is:",self.acc_no)
        print("ammont is:",self.balance)
#main
a1=account()
a1.deposite(1929)
a1.withdraw(1000000000000000000000000000000)
a1.show_detail()