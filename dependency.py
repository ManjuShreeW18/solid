from abc import ABC, abstractmethod

# Abstract Sender (interface)
class Sender(ABC):
    @abstractmethod
    def send(self, msg):  # <- Fixed: add msg parameter
        pass

# Concrete implementations
class Email(Sender):
    def send(self, msg):
        print("the msg is:", msg)

class Sms(Sender):
    def send(self, msg):
        print("the msg is", msg)

# High-level class depending on abstraction
class Notify:
    def __init__(self, s1: Sender):
        self.s1 = s1

    def notify(self, msg):
        self.s1.send(msg)

# Usage
e = Email()
s = Sms()

n1 = Notify(e)
n2 = Notify(s)

n1.notify("Hi Manju")
n2.notify("I'm from Winwire")
