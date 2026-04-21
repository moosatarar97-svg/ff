try:
    age_s = int(input("Enter your age: "))

    if age_s % 2 == 0:
        print("Age is even")
    else:
        print("Age is odd")
except ValueError:
    print("Please enter a valid number")