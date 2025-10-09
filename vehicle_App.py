import streamlit as st

# Import your classes from vehicle.py if needed, or redefine them here for demo
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def start(self):
        return f"{self.brand} {self.model} is starting."

class Car(Vehicle):
    def play_music(self):
        return f"{self.brand} {self.model} is playing music."

class ElectricCar(Car):
    def charge(self):
        return f"{self.brand} {self.model} is charging."

class SmartDevice:
    def connect_wifi(self):
        return "Connecting to WiFi..."

class SmartCar(Car, SmartDevice):
    def auto_drive(self):
        return f"{self.brand} {self.model} is driving automatically."

class Bike(Vehicle):
    def kick_start(self):
        return f"{self.brand} {self.model} is kick-started."

class ElectricSmartCar(SmartCar, ElectricCar):
    def autopilot_mode(self):
        return f"{self.brand} {self.model} is in autopilot mode."

# Streamlit UI
st.title("Vehicle Feature Demo")

vehicle_types = {
    "Car": Car,
    "ElectricCar": ElectricCar,
    "SmartCar": SmartCar,
    "Bike": Bike,
    "ElectricSmartCar": ElectricSmartCar
}

vehicle_type = st.selectbox("Select Vehicle Type", list(vehicle_types.keys()))
brand = st.text_input("Brand", "Tesla")
model = st.text_input("Model", "Model S")

# Map features to class methods
features_dict = {
    "Car": ["start", "play_music"],
    "ElectricCar": ["start", "play_music", "charge"],
    "SmartCar": ["start", "play_music", "connect_wifi", "auto_drive"],
    "Bike": ["start", "kick_start"],
    "ElectricSmartCar": ["start", "play_music", "connect_wifi", "auto_drive", "charge", "autopilot_mode"]
}

feature = st.selectbox("Features", features_dict[vehicle_type])

if st.button("Run Feature"):
    vehicle_class = vehicle_types[vehicle_type]
    obj = vehicle_class(brand, model)
    # SmartCar and ElectricSmartCar inherit connect_wifi from SmartDevice
    result = getattr(obj, feature)()
    st.success(result)