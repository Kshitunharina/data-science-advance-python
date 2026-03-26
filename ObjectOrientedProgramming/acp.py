# Define a class (Blueprint)
class Robot:
    
    # Constructor (initializes object properties)
    def __init__(self, name, model, purpose):
        self.name = name
        self.model = model
        self.purpose = purpose

    # Method to introduce the robot
    def introduce(self):
        print("Hello! I am a robot")
        print("My name is:", self.name)
        print("Model:", self.model)
        print("Purpose:", self.purpose)

    # Another method (behavior)
    def work(self):
        print(self.name, "is now performing its task.")

# Create an object (instance of class)
robot1 = Robot("RoboX", "RX-2026", "Helping humans")

# Call methods
robot1.introduce()
robot1.work()