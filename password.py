import random
import string

print("=" * 40)
print("      PASSWORD GENERATOR")
print("=" * 40)

# Get password length
while True:
    try:
        length = int(input("Enter password length (minimum 4): "))
        if length >= 4:
            break
        else:
            print("Password length must be at least 4.")
    except ValueError:
        print("Please enter a valid number.")

# Character options
use_upper = input("Include Uppercase Letters? (y/n): ").lower()
use_lower = input("Include Lowercase Letters? (y/n): ").lower()
use_digits = input("Include Numbers? (y/n): ").lower()
use_symbols = input("Include Special Characters? (y/n): ").lower()

characters = ""
password = []

# Ensure at least one character from each selected category
if use_upper == "y":
    characters += string.ascii_uppercase
    password.append(random.choice(string.ascii_uppercase))

if use_lower == "y":
    characters += string.ascii_lowercase
    password.append(random.choice(string.ascii_lowercase))

if use_digits == "y":
    characters += string.digits
    password.append(random.choice(string.digits))

if use_symbols == "y":
    characters += string.punctuation
    password.append(random.choice(string.punctuation))

# Check if user selected at least one option
if not characters:
    print("\nError: You must select at least one character type!")
    exit()

# Fill the remaining password length
while len(password) < length:
    password.append(random.choice(characters))

# Shuffle the password
random.shuffle(password)

# Convert list to string
password = "".join(password)

# Display password
print("\n" + "=" * 40)
print("Generated Password:")
print(password)
print("=" * 40)

# Password Strength Checker
strength = 0

if length >= 8:
    strength += 1
if any(c.isupper() for c in password):
    strength += 1
if any(c.islower() for c in password):
    strength += 1
if any(c.isdigit() for c in password):
    strength += 1
if any(c in string.punctuation for c in password):
    strength += 1

print("\nPassword Strength:")

if strength == 5:
    print("★★★★★ Very Strong")
elif strength == 4:
    print("★★★★☆ Strong")
elif strength == 3:
    print("★★★☆☆ Medium")
elif strength == 2:
    print("★★☆☆☆ Weak")
else:
    print("★☆☆☆☆ Very Weak")