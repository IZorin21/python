import random
import time
from inputimeout import inputimeout, TimeoutOccurred
from colorama import Fore, init


init(autoreset=True) 

def show_menu():
    print(Fore.BLUE + "\n----- Number Guessing Game -----")
    print(Fore.BLUE + "1. Start Game")
    print(Fore.BLUE + "2. Instructions")
    print(Fore.BLUE + "3. Exit")

def instructions():
    print(Fore.BLUE + "\nInstructions:")
    print(Fore.BLUE + "1. Choose a number range to guess from.")
    print(Fore.BLUE + "2. Try to guess the number within the allowed attempts.")
    print(Fore.BLUE + "3. You have 60 seconds total per game.")
    print(Fore.BLUE + "4. Hints will appear after 3 wrong guesses.")

def start_game():
# Choose difficulty
    while True:
        difficulty = input("Choose difficulty (easy/medium/hard): ").lower()
        if difficulty in ["easy", "medium", "hard"]:
            break
        print(Fore.RED + "Invalid choice! Enter easy, medium, or hard.")

    if difficulty == "easy":
        max_attempts = 10
    elif difficulty == "hard":
        max_attempts = 5
    else:
        max_attempts = 7

# Get number bounds
    while True:
        try:
            low = int(input("Enter the Lower Bound: "))
            break
        except ValueError:
            print(Fore.RED + "Enter a valid number!")
    while True:
        try:
            high = int(input("Enter the Upper Bound: "))
            if high <= low:
                print(Fore.RED + "Upper bound must be greater than lower bound!")
                continue
            break
        except ValueError:
            print(Fore.RED + "Enter a valid number!")

    num = random.randint(low, high)
    attempts = 0
    start_time = time.time()

    print(Fore.CYAN + f"\nYou have {max_attempts} attempts and 60 seconds to guess the number between {low} and {high}.")

    while attempts < max_attempts:
        attempts += 1
        remaining_time = 60 - (time.time() - start_time)
        if remaining_time <= 0:
            print(Fore.RED + "Time's up! Game over.")
            return

        print(Fore.MAGENTA + f"Remaining time: {int(remaining_time)} seconds | Attempts left: {max_attempts - attempts + 1}")
        try:
            guess = int(inputimeout(prompt=f"Attempt {attempts}: Enter your guess: ", timeout=remaining_time))
        except TimeoutOccurred:
            print(Fore.RED + "Time's up! Game over.")
            return
        except ValueError:
            print(Fore.RED + "Enter a valid number!")
            attempts -= 1
            continue

        if guess == num:
            print(Fore.GREEN + f"Correct! The number is {num}. You guessed it in {attempts} attempts.")
            return
        elif guess > num:
            print(Fore.RED + f"Too high! Attempts left: {max_attempts - attempts}")
        else:
            print(Fore.RED + f"Too low! Attempts left: {max_attempts - attempts}")

# Provide hints after 3 wrong attempts
        if attempts == 3:
            if num % 2 == 0:
                print(Fore.YELLOW + "Hint: The number is even.")
            else:
                print(Fore.YELLOW + "Hint: The number is odd.")

# If all attempts are used
    print(Fore.RED + f"Sorry! The number was {num}. Better luck next time.")

# Main Menu Loop
while True:
    show_menu()
    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        start_game()
# Ask if the player wants to play again
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again != 'y':
            print(Fore.CYAN + "Thanks for playing! Goodbye!")
            break
    elif choice == "2":
        instructions()
    elif choice == "3":
        print(Fore.CYAN + "Goodbye!")
        break
    else:
        print(Fore.RED + "Invalid choice! Please enter 1, 2, or 3.")
