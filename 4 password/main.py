import random
import string


LOWERCASE = string.ascii_lowercase
UPPERCASE = string.ascii_uppercase
DIGITS = string.digits
SPECIAL = "!@#$%^&*"
ALL_CHARACTERS = LOWERCASE + UPPERCASE + DIGITS + SPECIAL


def has_lowercase(password):
    return any(character in LOWERCASE for character in password)


def has_uppercase(password):
    return any(character in UPPERCASE for character in password)


def has_digit(password):
    return any(character in DIGITS for character in password)


def has_special(password):
    return any(character in string.punctuation for character in password)


def generate_password():
    characters = [
        random.choice(LOWERCASE),
        random.choice(UPPERCASE),
        random.choice(DIGITS),
        random.choice(SPECIAL),
    ]
    characters.extend(random.choice(ALL_CHARACTERS) for _ in range(8))
    random.shuffle(characters)
    return "".join(characters)


def main():
    password = input("Enter a password: ")
    missing = []

    if len(password) < 8:
        missing.append("at least 8 characters")
    if not has_lowercase(password):
        missing.append("a lowercase letter")
    if not has_uppercase(password):
        missing.append("an uppercase letter")
    if not has_digit(password):
        missing.append("a number")
    if not has_special(password):
        missing.append("a special character")

    if not missing:
        print("Strong password.")
    else:
        print("Weak password. Missing: " + ", ".join(missing))
        print("Suggested password: " + generate_password())


if __name__ == "__main__":
    main()
