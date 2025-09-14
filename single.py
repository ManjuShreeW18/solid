class Student:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def show(self):
        print(f"name:{self.name}")

    def leave_balance(self,days):
        if days<=self.balance:
            self.balance-=days
            print(f"leave granted for {days} balace is {self.balance}")
        else:
            print("noleave balance")
class data_repository:

    def dbsave(self):
        print("data saved to database")

s1=Student("manju",10)
s1.show()
s1.leave_balance(3)
d1=data_repository()
d1.dbsave()

    
        