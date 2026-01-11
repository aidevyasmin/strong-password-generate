import random
import string

print("=== Strong Password Generator ===")

length = int(input("Password length enter karo: "))

use_letters = input("Letters use karne hain? (y/n): ").lower()
use_numbers = input("Numbers use karne hain? (y/n): ").lower()
use_symbols = input("Symbols use karne hain? (y/n): ").lower()

characters = ""

if use_letters == 'y':
    characters += string.ascii_letters
if use_numbers == 'y':
    characters += string.digits
if use_symbols == 'y':
    characters += string.punctuation

if characters == "":
    print("❌ Aap ne koi option select nahi kiya!")
else:
    password = ""
    for i in range(length):
        password += random.choice(characters)

    print("\n✅ Your Generated Password is:", password)
