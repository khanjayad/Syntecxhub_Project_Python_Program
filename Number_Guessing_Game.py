# guessGame.py
import random

def choose_difficulty():
    print("Select Difficulty Level:")
    print("1. Easy   (1 - 20)")
    print("2. Medium (1 - 50)")
    print("3. Hard   (1 - 100)")

    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == "1":
            return 20
        elif choice == "2":
            return 50
        elif choice == "3":
            return 100
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


def play_game(best_score):
    max_range = choose_difficulty()
    secret_number = random.randint(1, max_range)
    attempts = 0

    print(f"\nI have picked a number between 1 and {max_range}. Try to guess it!")

    while True:
        guess = input("Enter your guess: ")

        if not guess.isdigit():
            print("Please enter a valid number!")
            continue

        guess = int(guess)
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"\n🎉 Correct! The number was {secret_number}.")
            print(f"Attempts: {attempts}")
            if best_score is None or attempts < best_score:
                print("✨ NEW BEST SCORE! ✨")
                best_score = attempts
            break

    return best_score


def main():
    best_score = None

    while True:
        best_score = play_game(best_score)
        print(f"\n🏆 Best Score (lowest attempts): {best_score}")

        again = input("\nDo you want to play again? (y/n): ").lower()
        if again != "y":
            print("\nThanks for playing! Goodbye 😊")
            break


if __name__ == "__main__":
    main()
