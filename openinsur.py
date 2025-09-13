from abc import ABC,abstractmethod
class Insurance(ABC):
    discount=0.10

    def __init__(self,is_loyal:bool):
        discount=0.10
        self.is_loyal=is_loyal

    def get_discount(self):
        if self.is_loyal:
            return self.discount
        else:
            return 0
        

    @abstractmethod
    def insur_type(self):
        pass

class HomeInsurance(Insurance):

    def insur_type(self):
        
        return "Home insurance"
    
class VehicleInsurance(Insurance):

    def insur_type(self):
        return "Vehicle Insurance"
    


h1=HomeInsurance(is_loyal=True)
v1=VehicleInsurance(is_loyal=False)
print(f"{h1.insur_type()} - {h1.get_discount() *100} %")
print(f"{v1.insur_type()} - {v1.get_discount() *100} %")