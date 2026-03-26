# Define a class
class ExpressionSolver:
    
    # Constructor
    def __init__(self, expression):
        self.expression = expression   # data (attribute)

    # Method to evaluate expression
    def solve(self):
        try:
            result = eval(self.expression)  # evaluate expression
            return result
        except Exception as e:
            return f"Error: {e}"

    # Method to display result
    def display(self):
        print("Expression:", self.expression)
        print("Result:", self.solve())


# Create object
exp1 = ExpressionSolver("10 + 5 * 2")

# Call method
exp1.display()