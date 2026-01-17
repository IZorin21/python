import random
import time
import sys

MAX_POSSIBLE_VEG_NUMBER = 20
start_time = time.time()
waitTime = 1
vegTable = ["CUCUMBER","CARROT", "SPINACH", "BROCCOLI",
            "POTATOES", "LETTUCE", "BEANS", "PEPPERS"]

def get_vegetable():
    vegetable = input("What is your favourite vegetable: ").strip()

    if vegetable:
        print("You entered:", vegetable)
        return vegetable

    print("Error: Vegetable name cannot be blank. Please try again.")
    vegetable = input("Second Try: Enter a vegetable name: ").strip()

    if vegetable:
        print("You entered:", vegetable)
        return vegetable
    else:
        print("Error: Second attempt failed. Closing program.")
        sys.exit()


def get_number():
    try:
        vegNum = int(input("How many of your favourite vegetables could you eat? "))
    except ValueError:
        vegNum = 0 

    if 1 <= vegNum <= 20:
        print("You entered:", vegNum)
        return vegNum

    print("Error: Number must be between 1 and 20. Please try again.")

    try:
        vegNum = int(input("Second Try: Enter a number between 1 and 20: "))
    except ValueError:
        vegNum = 0

    if 1 <= vegNum <= 20:
        print("You entered:", vegNum)
        return vegNum
    else:
        print("Error: Second attempt failed. Closing program.")
        sys.exit()

while True:

    vegName = get_vegetable()
    vegNameUpper = vegName.upper()


    index = 0
    found = False

    while index < len(vegTable) and not found:
        if vegNameUpper == vegTable[index]:
            found = True
        else:
            index += 1


    if not found:
        print(f"\nThe computer does NOT like {vegName}!")
        print("No contest today. Goodbye!")
    else:

        vegNum = get_number()

        print(f"\nYou could eat {vegNum} {vegName}.")

        vegNumRandom = random.randint(1, MAX_POSSIBLE_VEG_NUMBER)
        print(f"The computer can eat {vegNumRandom} {vegName}.\n")

        print("--------------------------------")
        print("VEGETABLE EATING CONTEST RESULTS")
        print("--------------------------------")

        if vegNum > vegNumRandom:
            print(f"You win! You ate more {vegName}s than the computer!")
        elif vegNum < vegNumRandom:
            print(f"The computer wins! It ate more {vegName}s than you!")
        else:
            print(f"It's a tie! You and the computer both ate {vegNum} {vegName}s!")

    print("\nThanks for playing!")


    choice = input("Do you want to play again? (y/n): ").strip().lower()
    if choice != 'y':
        print("Program ended.")
        break