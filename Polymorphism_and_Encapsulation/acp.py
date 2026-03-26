# Base class (Parent class)
class Shape:
    def area(self):
        pass   # Abstract method (to be overridden)


# Derived class: Rectangle
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Derived class: Square
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


# Derived class: Triangle
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Main program
print("Choose Shape:")
print("1. Rectangle")
print("2. Square")
print("3. Triangle")

choice = int(input("Enter your choice: "))

if choice == 1:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    shape = Rectangle(l, w)

elif choice == 2:
    s = float(input("Enter side: "))
    shape = Square(s)

elif choice == 3:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    shape = Triangle(b, h)

else:
    print("Invalid choice!")
    exit()

print("Area =", shape.area())