import random


def play():
    low, high = 1, 100
    secret = random.randint(low, high)
    attempts = 0

    print(f"\nI'm thinking of a number between {low} and {high}.")
    print("Can you guess it?\n")

    while True:
        raw = input("Your guess: ")
        try:
            guess = int(raw)
        except ValueError:
            print("Please enter a valid integer.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"\nYou got it in {attempts} {'attempt' if attempts == 1 else 'attempts'}!")
            break

    return attempts


def main():
    print("=== Number Guessing Game ===")

    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
