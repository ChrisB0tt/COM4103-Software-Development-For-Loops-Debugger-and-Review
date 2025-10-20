attempts = 4

for _ in range(attempts):
    password = "password123"
    passwordInput = input("Enter password: ")

    if passwordInput == password:
        print("Password is correct")
        break
    else:
        attempts -= 1
        print(f"You have {attempts} attempts left")
        print("Incorrect password")
else:
    print(f"You have 0 attempts left")
    print("You are locked out of the system and you should contact the administrator for more information")

