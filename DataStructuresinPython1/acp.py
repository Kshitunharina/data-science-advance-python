import random

# Class definition
class GuessGame:
    
    # Constructor
    def __init__(self, lower=1, upper=100):
        self.lower = lower
        self.upper = upper
        self.secret_number = random.randint(lower, upper)
        self.attempts = 0

    # Method to start the game
    def play(self):
        print(f"Guess a number between {self.lower} and {self.upper}")

        while True:
            guess = int(input("Enter your guess: "))
            self.attempts += 1

            if guess < self.secret_number:
                print("Too low! Try again.")
            elif guess > self.secret_number:
                print("Too high! Try again.")
            else:
                print(f"Correct! You guessed in {self.attempts} attempts.")
                break


# Create object
game = GuessGame()

# Start game
game.play()