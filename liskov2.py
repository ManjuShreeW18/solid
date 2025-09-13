class KitchenAppli:

    def on(self):
        print("it ones")

    def off(self):
        print("it offs")

class TempKitchenAppli(KitchenAppli):

    def temp(self):
        print("the temperature is")

class Toaster(TempKitchenAppli):

    def on(self):
        print("toaster it ones")

    def off(self):
        print("toaster it offs")

    def temp(self):
        print("the temperature is 180")

class juicer(KitchenAppli):

    def on(self):
        print("juicer it ones")

    def off(self):
        print("juicer it offs")

def start_appli(appli:KitchenAppli):

    appli.on()
    appli.off()

def show_temp(temperature:TempKitchenAppli):
    
    temperature.temp()

t1=Toaster()
j1=juicer()

start_appli(t1)
show_temp(t1)
start_appli(j1)
