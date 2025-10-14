class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def start(self):
        print(f"{self.brand} {self.model} is starting.")
# Child class inherits from Vehicle
class Car(Vehicle):
    def play_music(self):
        print(f"{self.brand} {self.model} is playing music.")
class ElectricCar(Car):
    def charge(self):
        print(f"{self.brand} {self.model} is charging.")
class SmartDevice:
    def connect_wifi(self):
        print("Connecting to WiFi...")
class SmartCar(Car, SmartDevice):
    def auto_drive(self):
        print(f"{self.brand} {self.model} is driving automatically.")
class Bike(Vehicle):
    def kick_start(self):
        print(f"{self.brand} {self.model} is kick-started.")
class ElectricSmartCar(SmartCar, ElectricCar):
    def autopilot_mode(self):
        print(f"{self.brand} {self.model} is in autopilot mode.")
# Example usage
esc = ElectricSmartCar("Tesla", "Model S")
esc.start() # From Vehicle
esc.play_music() # From Car
esc.connect_wifi() # From SmartDevice
esc.charge() # From ElectricCar
esc.autopilot_mode() # Own method
# Example usage
my_bike = Bike("Honda", "CBR")
my_bike.start() # Inherited from Vehicle
my_bike.kick_start() # Bike-specific method
# Example usage
my_smart_car = SmartCar("Tesla", "Model X")
my_smart_car.start() # From Car → Vehicle
my_smart_car.connect_wifi()# From SmartDevice
my_smart_car.auto_drive() # Own method
# Example usage
my_car = Car("Toyota", "Supra")
my_car.start() # Inherited method
my_car.play_music() # Child method
# Example usage
my_electric_car = ElectricCar("Tesla", "Model 3")
my_electric_car.start() # Inherited from Vehicle
my_electric_car.play_music() # Inherited from Car
my_electric_car.charge() # ElectricCar method