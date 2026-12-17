# SecurePass 🔐

A beginner-friendly cybersecurity tool written in Python that generates random strong passwords and checks the strength of existing ones.

Built for the **Lenovo LEAP: NextGen Scholar Program** (Cybersecurity Capstone, Milestone 8).

## Problem

Weak and reused passwords are one of the most common causes of hacked accounts. SecurePass helps users create strong passwords and understand what makes a password weak.

## Features

- Secure random password generation using Python's `secrets` module
- Custom length (8-64 characters) and optional symbols
- Guaranteed mix of lowercase, uppercase, numbers and symbols
- Strength checker with a score from 0 to 6
- Entropy estimate in bits
- Clear suggestions to improve weak passwords
- Simple menu with input validation

## Requirements

- Python 3.8 or higher
- No external libraries needed (uses only built-in modules)

## How to Run

1. Download or clone this repository.
2. Open a terminal (Command Prompt on Windows) in the project folder.
3. Run:

   ```
   python password_generator.py
   ```

   (On Mac/Linux use `python3 password_generator.py`)

4. Choose an option from the menu.

## Example

```
=============================================
   SecurePass - Password Generator & Checker
=============================================

1. Generate a strong password
2. Check my password strength
3. Exit
Choose an option (1-3):
```

## Tech Stack

Python 3, `secrets`, `string`, `math`

## Future Scope

- GUI or web interface
- Checking passwords against known data breaches
- Encrypted password vault
- Passphrase generator
- Copy-to-clipboard with auto-clear

## Disclaimer

This project is for educational purposes. Never share your real passwords in screenshots or public places.

## Author

Vishal
