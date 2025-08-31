# Number Guessing Game 
# The computer picks a random number between 1 and 100.
# The player guesses until they find the number.
# After each guess, the game shows "Too High" or "Too Low".
# The game tracks attempts, remembers the best score, 
# and lets the player play multiple rounds.


import random

print(" Welcome to the Number Guessing Game ")

high_score = None

while True:
    number = random.randint(1, 100)
    attempts = 0
    
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number within the range 1–100.")
                continue

            if guess < number:
                print("Too Low!")
            elif guess > number:
                print("Too High!")
            else:
                print(f"Correct! You guessed it in {attempts} attempts.")
                if high_score is None or attempts < high_score:
                    high_score = attempts
                    print(f"🏆 New High Score: {high_score} attempts!")
                break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    choice = input("Do you want to play again? (y/n): ").strip().lower()
    if choice != "y":
        print("Thanks for playing! Goodbye ")
        break
