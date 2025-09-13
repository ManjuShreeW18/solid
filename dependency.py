from abc import ABC,abstractmethod
# Abstract Sender (interface)
class Sender(ABC):
    @abstractmethod
    def send(self):
        pass

    # Concrete implementations
class Email(Sender):
    def send(self,msg):
        print("the msg is:",msg)

class Sms(Sender):
    def send(self,msg):
        print("the msg is ",msg)
        
# High-level class depending on abstraction

class Notify:
    def __init__(self,sender):
        self.sender=sender

    def notify(self,msg):
        self.sender.send(msg)

e=Email()
s=Sms()

n1=Notify(e)
n2=Notify(s)

n1.notify("Hi manju")
n2.notify("I'm from winwire")
        
