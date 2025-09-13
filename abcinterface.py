from abc import ABC, abstractmethod

# Interfaces
class Printer(ABC):
    @abstractmethod
    def print_doc(self, doc):
        pass

class Scanner(ABC):
    @abstractmethod
    def scan_doc(self, doc):
        pass

class Fax(ABC):
    @abstractmethod
    def fax_doc(self, doc):
        pass

# Implementations

class P1(Printer):
    def print_doc(self, doc):
        print(f"Printing: {doc}")

class P2(Printer, Scanner):
    def print_doc(self, doc):
        print(f"Printing: {doc}")

    def scan_doc(self, doc):
        print(f"Scanning: {doc}")

class P3(Printer, Scanner, Fax):
    def print_doc(self, doc):
        print(f"Printing: {doc}")

    def scan_doc(self, doc):
        print(f"Scanning: {doc}")

    def fax_doc(self, doc):
        print(f"Faxing: {doc}")

# Using them

p1 = P1()
p1.print_doc("file1.txt")

p2 = P2()
p2.print_doc("file2.txt")
p2.scan_doc("file2.txt")

p3 = P3()
p3.print_doc("file3.txt")
p3.scan_doc("file3.txt")
p3.fax_doc("file3.txt")
