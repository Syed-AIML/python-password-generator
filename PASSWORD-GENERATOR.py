
import random
import string

# Character pools
password = ""
Character = ""
count = 0

# User input
try:
    length = int(input("Enter password length: "))

    upper = input("Include uppercase? (YES/NO): ").upper()
    lower = input("Include lowercase? (YES/NO): ").upper()
    number = input("Include numbers? (YES/NO): ").upper()
    punctuation = input("Include special characters? (YES/NO): ").upper()

    # Validate YES/NO inputs
    choices = [upper, lower, number, punctuation]

    if any(choice not in ("YES", "NO") for choice in choices):
        print("ERROR: Enter only YES or NO!")

    else:
        # Build character pool and guarantee one of each selected type
        if upper == "YES":
            Character += string.ascii_uppercase
            password += random.choice(string.ascii_uppercase)
            count += 1

        if lower == "YES":
            Character += string.ascii_lowercase
            password += random.choice(string.ascii_lowercase)
            count += 1

        if number == "YES":
            Character += string.digits
            password += random.choice(string.digits)
            count += 1

        if punctuation == "YES":
            Character += string.punctuation
            password += random.choice(string.punctuation)
            count += 1

        # Validate selections and length
        if count < 2:
            print("ERROR: Select at least two character types!")

        elif length < count:
            print("ERROR: Password length is too small!")

        else:
            # Generate remaining characters
            remaining = length - len(password)

            for i in range(remaining):
                char = random.choice(Character)
                password += char

            # Shuffle password
            password = list(password)
            random.shuffle(password)
            password = "".join(password)

            # Display password
            print("\nGenerated Password:", password)

            # Requirements checklist
            print("\nPassword Requirements:")

            if upper == "YES":
                print("Uppercase:", any(c in string.ascii_uppercase for c in password))

            if lower == "YES":
                print("Lowercase:", any(c in string.ascii_lowercase for c in password))

            if number == "YES":
                print("Numbers:", any(c in string.digits for c in password))

            if punctuation == "YES":
                print("Special characters:", any(c in string.punctuation for c in password))

            print("Correct length:", len(password) == length)

except ValueError:
    print("ERROR: Please enter a valid number for password length!")
