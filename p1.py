import random

number = random.randint(1, 10)  # Computer chooses a number

print("🔢 Welcome to the Number Guessing Game!")

while True:
    guess = int(input("Guess a number between 1 and 10: "))

    if guess > number:
        print("Too high! Try again.")
    elif guess < number:
        print("Too low! Try again.")
    else:
        print("🎉 Correct! You guessed the number.")
        break
