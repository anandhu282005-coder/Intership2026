class Thermostat:
    def __init__(self, current_temp):
        self.current_temp = current_temp

    def set_temp(self, new_temp):
        if 18 <= new_temp <= 30:
            self.current_temp = new_temp
            print("Temperature updated to", new_temp, "°C")
        else:
            print("Error: Temperature out of safe limits.")


# Creating object
thermo = Thermostat(22)

# Valid temperature
thermo.set_temp(25)

# Invalid temperature
thermo.set_temp(35)