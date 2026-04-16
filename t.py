import string
import random

characters = string.ascii_letters + string.digits + string.punctuation
length = int(input("Enter password length: "))

password = ""
for x in range(length):
    password += random.choice(characters)

    print("Your new password is:", password)
    
