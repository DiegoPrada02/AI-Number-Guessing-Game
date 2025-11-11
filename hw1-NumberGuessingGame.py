import random

def number_guessing_game():
    print("I have selected a number between 1 and 100.")
    print('Type "exit" at any time to end the game.')

    # Generates a random number between 1 and 100
    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("Enter your guess: ")

        if user_input.lower() == "exit":
            print("Ending the game...")
            break

        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

        attempts += 1

        if guess < number_to_guess:
            print("Higher")
        elif guess > number_to_guess:
            print("Lower")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            break

# Run the game
number_guessing_game()
