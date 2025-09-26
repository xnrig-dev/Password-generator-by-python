import random
import string

def generate_password():
    length = int(input("Enter the desired password length: ").strip())
    include_uppercase = input("Include uppercase letters? (yes/no): ").strip().lower()
    include_special   = input("Include special characters? (yes/no): ").strip().lower()
    include_digits    = input("Include digits? (yes/no): ").strip().lower()

    if length < 4:
        print("Password length should be at least 4 to include all character types.")
        return

    lower     = string.ascii_lowercase
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else ""
    special   = string.punctuation      if include_special   == "yes" else ""
    digits    = string.digits           if include_digits    == "yes" else ""

    all_chars = lower + uppercase + special + digits
    if not all_chars:
        print("At least one character set must be selected.")
        return

    required = []
    if include_uppercase == "yes":
        required.append(random.choice(uppercase))
    if include_special == "yes":
        required.append(random.choice(special))
    if include_digits == "yes":
        required.append(random.choice(digits))

    remaining = length - len(required)
    password  = required + [random.choice(all_chars) for _ in range(remaining)]
    random.shuffle(password)
    return "".join(password)

print(generate_password())