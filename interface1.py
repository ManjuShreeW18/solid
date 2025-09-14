from abc import ABC,abstractmethod

class Printer(ABC):
    @abstractmethod
    def print1(self,doc):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan(self,doc):
        pass

class Faxmachine(ABC):
    @abstractmethod
    def fax(self,doc):
        pass

class Multifunction(Printer,Scanner,Faxmachine):

    def print1(self, doc):
        print("the print doc is ",doc)

    def scan(self, doc):
        print("the scan is ",doc)

    def fax(self, doc):
        print("the fax copy is ",doc)

class PriterNScanner(Printer,Scanner):

    def print1(self, doc):
        print("the print doc is ",doc)

    def scan(self, doc):
        print("the scan is ",doc)


def show_copy(p1:Printer,doc):
    p1.print1(doc)

def show_fax(f1:Faxmachine,doc):
    f1.fax(doc)



doc="my report"

show_copy(PriterNScanner(),doc)
show_fax(Multifunction(),doc)



