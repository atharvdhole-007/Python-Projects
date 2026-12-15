from logo import logo
import random


def guess_num_game():
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 to 100.")
    num = random.choice(range(1, 101))

    level = input("Choose a difficulty. Type 'easy' or hard: ")
    attempt = 0

    if (level == 'hard'):
        attempt = 5
    else:
        attempt = 10

    print(f"You have {attempt} attempts to guess the number.")


    while (attempt is not 0):
        attempt -= 1
        guess = int(input("Make a Guess: "))
        if (guess == num):
            print("You win")
            repeat = input("Wanna play again?. Type 'yes' to continue")
            if (repeat == 'yes'):
                guess_num_game()
            else:
                print("Thank you for playing. Have a Good Day... ")
            break
        elif (guess > num):
            print("Too high.")
        else:
            print("Too Low.")

        print("Guess again.")
        print(f"You have {attempt} left.")

        if (attempt == 0):
            print("You Lost. Better Luck next time!...")
            repeat = input("Wanna play again?. Type 'yes' to continue: ")
            if (repeat == 'yes'):
                guess_num_game()
            else:
                print("Thank you for playing. Have a Good Day... ")
            break
        
guess_num_game()
