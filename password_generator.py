"""
SecurePass - Random Strong Password Generator and Strength Checker
A beginner-friendly cybersecurity project written in Python.
"""

import math
import secrets
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?"


def generate_password(length=16, use_symbols=True):
    """Create a random password that contains every selected character type."""
    if length < 8:
        raise ValueError("Password length must be at least 8.")

    pools = [LOWER, UPPER, DIGITS]
    if use_symbols:
        pools.append(SYMBOLS)

    # Step 1: take one character from each pool so all types are included
    chars = [secrets.choice(pool) for pool in pools]

    # Step 2: fill the remaining length with random characters from all pools
    all_chars = "".join(pools)
    chars += [secrets.choice(all_chars) for _ in range(length - len(chars))]

    # Step 3: shuffle so the guaranteed characters are not always at the start
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def check_strength(password):
    """Score a password from 0 to 6 and return (label, score, tips, entropy)."""
    score = 0
    tips = []

    if len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 8 characters.")
    if len(password) >= 12:
        score += 1
    else:
        tips.append("Use 12 or more characters for better security.")

    pool_size = 0
    if any(c in LOWER for c in password):
        score += 1
        pool_size += 26
    else:
        tips.append("Add lowercase letters (a-z).")
    if any(c in UPPER for c in password):
        score += 1
        pool_size += 26
    else:
        tips.append("Add uppercase letters (A-Z).")
    if any(c in DIGITS for c in password):
        score += 1
        pool_size += 10
    else:
        tips.append("Add numbers (0-9).")
    if any(c in SYMBOLS for c in password):
        score += 1
        pool_size += len(SYMBOLS)
    else:
        tips.append("Add symbols like ! @ # $ %.")

    # Entropy = estimated number of 'bits' of randomness (higher is better)
    entropy = len(password) * math.log2(pool_size) if pool_size else 0

    if score <= 2:
        label = "WEAK"
    elif score <= 4:
        label = "MEDIUM"
    elif score == 5:
        label = "STRONG"
    else:
        label = "VERY STRONG"

    return label, score, tips, entropy


def ask_length():
    """Ask the user for a password length and handle wrong input safely."""
    text = input("Enter password length (8-64, press Enter for 16): ").strip()
    if text == "":
        return 16
    if not text.isdigit():
        print("Please enter a number.")
        return None
    length = int(text)
    if length < 8 or length > 64:
        print("Length must be between 8 and 64.")
        return None
    return length


def main():
    print("=" * 45)
    print("   SecurePass - Password Generator & Checker")
    print("=" * 45)

    while True:
        print("\n1. Generate a strong password")
        print("2. Check my password strength")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            length = ask_length()
            if length is None:
                continue
            symbols = input("Include symbols? (y/n): ").strip().lower() != "n"
            password = generate_password(length, symbols)
            label, score, tips, entropy = check_strength(password)
            print(f"\nGenerated password : {password}")
            print(f"Strength           : {label} ({score}/6)")
            print(f"Estimated entropy  : {entropy:.1f} bits")

        elif choice == "2":
            password = input("Type a password to test: ")
            if password == "":
                print("Nothing entered.")
                continue
            label, score, tips, entropy = check_strength(password)
            print(f"\nStrength          : {label} ({score}/6)")
            print(f"Estimated entropy : {entropy:.1f} bits")
            if tips:
                print("Suggestions:")
                for tip in tips:
                    print(f"  - {tip}")
            else:
                print("Great! No improvements needed.")

        elif choice == "3":
            print("Goodbye! Stay secure.")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
