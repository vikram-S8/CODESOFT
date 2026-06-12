import random
import string

length = int(input("Enter password length: "))

print("\nSelect Password Complexity")
print("1. Numbers Only")
print("2. Letters Only")
print("3. Letters and Numbers")
print("4. Letters, Numbers, and Symbols")

choice = input("Enter choice (1/2/3/4): ")

if choice == '1':
    characters = string.digits

elif choice == '2':
    characters = string.ascii_letters

elif choice == '3':
    characters = string.ascii_letters + string.digits

elif choice == '4':
    characters = string.ascii_letters + string.digits + string.punctuation

else:
    print("Invalid Choice")
    exit()

password = ''.join(random.choice(characters) for _ in range(length))

print("\nGenerated Password:", password)