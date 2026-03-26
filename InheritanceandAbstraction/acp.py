# Base class (Parent class)
class Polygon:
    def __init__(self, name):
        self.name = name

    def area(self):
        pass   # Abstract method


# Rectangle class (inherits Polygon)
class Rectangle(Polygon):
    def __init__(self, length, breadth):
        super().__init__("Rectangle")
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


# Square class (inherits Polygon)
class Square(Polygon):
    def __init__(self, side):
        super().__init__("Square")
        self.side = side

    def area(self):
        return self.side * self.side


# Triangle class (inherits Polygon)
class Triangle(Polygon):
    def __init__(self, base, height):
        super().__init__("Triangle")
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Main program
while True:
    print("\n--- Area Calculator ---")
    print("1. Rectangle")
    print("2. Square")
    print("3. Triangle")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        l = float(input("Enter length: "))
        b = float(input("Enter breadth: "))
        shape = Rectangle(l, b)

    elif choice == 2:
        s = float(input("Enter side: "))
        shape = Square(s)

    elif choice == 3:
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        shape = Triangle(base, height)

    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
        continue

    print(f"Area of {shape.name} =", shape.area())