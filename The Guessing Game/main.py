import random

def start_game():
    # The computer picks a random number
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    while True:
        # Get user input
        user_input = input("Enter your guess: ")
        
        # Simple error handling to make sure input is a number
        if not user_input.isdigit():
            print("Please enter a valid number.")
            continue
            
        guess = int(user_input)
        attempts += 1

        # Check the guess
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You found it in {attempts} attempts.")
            break

# Run the project
start_game()