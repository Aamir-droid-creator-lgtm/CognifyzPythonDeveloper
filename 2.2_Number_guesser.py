import random

def number_guesser():
    print("Welcome to the number guesser game!")

    #Get custom range from user

    try:
        start = int(input("Enter the start of the range:"))
        end = int(input("Enter the end of the range:"))

        if start >= end:
            print("Invalid range. Start must be less than end.")
            return
    
        #Generating random number in the given range
        secret_number = random.randint(start, end)
        attempt = 0

        while True:
            guess = int(input(f"Guess a number between {start} and {end}: "))
            attempt+=1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congrats,you guessed the correct number in {attempt} attempt")
                break
    except ValueError:
        print("Invalid input. please enter numeric values>.")
    
#Run the game
number_guesser()


        
