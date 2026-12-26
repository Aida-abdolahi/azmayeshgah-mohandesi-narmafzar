import random


LEVELS = {
    "1": ("Easy", 20, 7),
    "2": ("Medium", 50, 6),
    "3": ("Hard", 100, 5),
}


def main():
    again = True
    while again:
        print("\n1. Easy (1-20, 7 attempts)")
        print("2. Medium (1-50, 6 attempts)")
        print("3. Hard (1-100, 5 attempts)")
        choice = input("Choose: ").strip()
        if choice not in LEVELS:
            return

        _level, maximum, attempts = LEVELS[choice]
        secret = random.randint(1, maximum)
        won = False

        for remaining in range(attempts, 0, -1):
            try:
                guess = int(input(f"Guess ({remaining} attempts left): "))
            except ValueError:
                print("Please enter a whole number.")
                continue

            if guess == secret:
                won = True
                print("Correct!")
                break
            print("The number is higher." if guess < secret else "The number is lower.")

        if not won:
            print(f"You lost. The number was {secret}.")

        answer = input("Play again? (y/n): ").strip()
        again = answer.lower() == "y"


if __name__ == "__main__":
    main()
