import random

def guessing_game():
    secret_number = random.randint(1,100)
    attempt = 0

    print("Guess the number between 1 and 100!")

    while True:
        try:
            user_input = int(input("Guess the number:"))
            attempt+=1

            if user_input < secret_number:
                print("Too low! Try again.")
            elif user_input > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congrats, you guessed the correct number in {attempt} attempt")
                break
        except ValueError:
            print("Please enter a valid number.")

#Starting the game
guessing_game()
            

