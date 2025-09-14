from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class Phonepay(Payment):
    def pay(self, amount):
        print(f"the amount credited is {amount}")

class Gpay(Payment):
    def pay(self, amount):
        print(f"the amount is {amount}")

class Processor:
    def __init__(self, p1:Payment):
        self.p1=p1

    def process(self,amount):
        self.p1.pay(amount)

pp=Phonepay()
g1=Gpay()

pr1=Processor(pp)
pr2=Processor(g1)

pr1.process(234)
pr2.process(300)
        

from abc import ABC,abstractmethod
class Sender(ABC):
    @abstractmethod
    def send(self,msg):
        pass

class Whatsapp(Sender):
    def send(self, msg):
        print(f"the msg is {msg}")

class Email(Sender):
    def send(self, msg):
        print(f"the msg is {msg}")

class Notify:
    def __init__(self,s1:Sender):
        self.s1=s1

    def alert(self,msg):
        self.s1.send(msg)

e1=Email()
w1=Whatsapp()

n1=Notify(e1)
n2=Notify(w1)     

n1.alert("Hi hello")
n2.alert("this is manju")