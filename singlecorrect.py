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
class saverepository:

    def savedb(self,employee): #we added employee to it
        print(f"data for {employee.name} saved to the database")

e1=Employee("manju",3543,6000000,10)
s1=saverepository()

e1.show()
e1.leave(2)

s1.savedb(e1)