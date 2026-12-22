

import random
import string


def generate_password(length=12, use_upper=True,
                      use_digits=True, use_symbols=True):

    if length < 1:
        return "Password length must be at least 1"

    # Create character collection
    chars = string.ascii_lowercase

    if use_upper:
        chars += string.ascii_uppercase

    if use_digits:
        chars += string.digits

    if use_symbols:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    # Calculate minimum required characters
    required = [random.choice(string.ascii_lowercase)]

    if use_upper:
        required.append(random.choice(string.ascii_uppercase))

    if use_digits:
        required.append(random.choice(string.digits))

    if use_symbols:
        required.append(random.choice("!@#$%^&*"))

    if length < len(required):
        return f"Length must be at least {len(required)}"

    # Fill remaining characters
    for _ in range(length - len(required)):
        required.append(random.choice(chars))

    # Shuffle characters
    random.shuffle(required)

    return "".join(required)


def strength_check(pwd):

    score = 0

    if len(pwd) >= 8:
        score += 1

    if any(c.isupper() for c in pwd):
        score += 1

    if any(c.isdigit() for c in pwd):
        score += 1

    if any(c in "!@#$%^&*" for c in pwd):
        score += 1

    levels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]

    return levels[score]


# Main program
if __name__ == "__main__":

    print("===== PASSWORD GENERATOR =====")

    length = int(input("Enter password length (default 12): ") or 12)

    pwd = generate_password(length)

    if pwd.startswith("Length must") or pwd.startswith("Password length"):
        print(pwd)

    else:
        print("\nGenerated Password:", pwd)
        print("Password Strength:", strength_check(pwd))

        # Generate 5 password options
        print("\n===== 5 PASSWORD OPTIONS =====")

        for i in range(5):
            print(f"{i+1}. {generate_password(length)}")