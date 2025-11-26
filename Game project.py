import random
print("= Number Guessing Game =")

# Computer chooses a random number between 1 and 50
secret_number = random.randint(1, 50)

attempts = 3
guess = 4

while guess != secret_number:
    try:
        guess = int(input("Enter your guess (1–50): "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("\n🎉 Correct! You guessed the number:", secret_number)
            print("Attempts:", attempts)

    except ValueError:
        print("Please enter numbers only!")

print("Thank you for playing!")