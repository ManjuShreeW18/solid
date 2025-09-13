class Employee:
    def __init__(self,name,id,salary,leave_balance):
        self.name=name
        self.id=id
        self.salary=salary
        self.leave_balance=leave_balance

    def leave(self,days):
        
        if self.leave_balance>=days:
            self.leave_balance-=days
            print(f"leave approved for {days} and balance is {self.leave_balance} ")

        else:
            print("leave balance completed")

    def show(self):
        print(f"name:{self.name} {self.id} {self.salary}")

    def savedb(self):
        print("data saved to the database")

e1=Employee("manju",3543,6000000,10)
e1.show()
e1.leave(2)
e1.savedb()






