try:
    age = int(input("Enter your age: "))

    if age <= 17:
        print("You are a child")
    elif age >= 66:
        print("You are a pensioner")
    elif age >= 18:
        print("You are an adult")
except ValueError:
    print("Please enter a number: ")