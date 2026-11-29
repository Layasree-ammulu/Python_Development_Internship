import random

# Generate a random number between 1 and 100
number = random.randint(1, 100)
attempts = 0

print("🎯 Welcome to the Guess the Number Game!")
print("I have selected a number between 1 and 100.")
print("Try to guess it!")

while True:
    guess = int(input("\nEnter your guess: "))
    attempts += 1

    if guess < number:
        print("Too low! Try a higher number.")
    elif guess > number:
        print("Too high! Try a lower number.")
    else:
        print(f"🎉 Congratulations! You guessed the number in {attempts} attempts.")
        break
