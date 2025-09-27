import random

lower_bound = 1
upper_bound = 100
max_attempts = 10

secret_number = random.randint(lower_bound, upper_bound)

def get_guess():
    while True:
        try:
            guess = int(input(f"Enter a number between {lower_bound} and {upper_bound}: "))
            if lower_bound <= guess <= upper_bound:
                return guess
            else:
                print(f"Please enter a number within the range {lower_bound} to {upper_bound}.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
def check_guess(guess, secret_number):
    if guess == secret_number:
        return "correct"
    elif guess < secret_number:
        return "low"
    else:
        return "high"
def play_game():
    attemps = 0
    won = False

    while attemps < max_attempts:
        attemps += 1
        guess = get_guess()
        result = check_guess(guess, secret_number)

        if result == "correct":
            print(f"\nCongratulations! You've guessed the number {secret_number} in {attemps} attempts.")
            won = True
            break
        else:
            print(f"Your guess is too {result}. Try again!")

    if not won:
        print(f"You ran out of attempts! The number was {secret_number}.")

if __name__ == "__main__":
    print("Welcome to the Number Guessing Game!")
    play_game()