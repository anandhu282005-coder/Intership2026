class SecurityGate:
    def __init__(self):
        self.pin = "1234"
        self.is_locked = True

    def unlock(self, entered_pin):
        if entered_pin == self.pin:
            self.is_locked = False
            print("Gate Unlocked")
        else:
            print("Incorrect PIN")


# Creating object
gate = SecurityGate()

# Trying to unlock
gate.unlock("1234")

# Checking status
print("Is Locked:", gate.is_locked)