class Printer:

    def print1(self,document):
        print(f"the document is: {document}")

class Scanner:

    def scan(self,document):
        print(f"the document is:{document}")

class Faxmachine:

    def fax(self,document):
        print(f"the document is:{document}")

class MultiFunction:

    def __init__(self,printer,scanner,faxmachine):
        self.printer=printer
        self.scanner=scanner
        self.faxmachine=faxmachine

    def print1(self,document):
        self.printer.print1(document)

    def scan(self,document):
        self.scanner.scan(document)

    def fax(self, document):
        self.faxmachine.fax(document)

p1=Printer()
s1=Scanner()
f1=Faxmachine()

mf=MultiFunction(p1,s1,f1)
mf.print1("my report")
mf.scan("my report")
mf.fax("my report")
        