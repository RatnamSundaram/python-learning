# Simple Number Guessing Game

import random

def play_game():
    print("=" * 40)
    print("   NUMBER GUESSING GAME")
    print("=" * 40)
    print("\nI'm thinking of a number between 1 and 100.")
    print("Can you guess it?\n")

    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False

    while not guessed:
        try:
            guess = int(input("Enter your guess: "))

            # Validate input range
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100!")
                continue

            attempts += 1

            if guess == secret_number:
                print(f"\nCongrats! You found the number in {attempts} attempts!")
                guessed = True

            elif guess < secret_number:
                remaining = secret_number - guess
                print(f"Too low! The number is higher. (Hint: {remaining} more)")

            else:
                remaining = guess - secret_number
                print(f"Too high! The number is lower. (Hint: {remaining} less)")

            # Encourage after certain attempts
            if attempts == 5:
                print("Hint: You're taking a while. Think about the range!")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

    # Show statistics
    if attempts <= 5:
        rating = "Excellent!"
    elif attempts <= 10:
        rating = "Good job!"
    else:
        rating = "Keep practicing!"

    print(f"\n{rating}")
    print(f"Secret number was: {secret_number}")
    print(f"Total attempts: {attempts}")

def main():
    while True:
        play_game()

        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()
        if play_again not in ['yes', 'y']:
            print("Thank you for playing! Goodbye!")
            break
        print("\n")

if __name__ == "__main__":
    main()
