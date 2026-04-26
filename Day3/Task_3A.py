print("Welcome to rollercoaster game!!")
height = int(input("Please enter your height in centimeters: "))
bill=0
if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("Please enter your age: "))
    if age < 12:
        bill = 5
        print("For Child ticket, need to pay 5$")
    elif age >= 12 and age < 18: # Logical Operators :- and, or, not
        bill = 10
        print("For Youth ticket, need to pay 10$")
    else:
        bill = 15
        print("For Adult ticket, need to pay 15$")

    wants_photo = input("Would you like to take a photo of you during drive? (y/n) - ").lower()
    if wants_photo == "y":
        bill += 3

    print(f"Your final bill is ${bill}")
else:
    print("You are not eligible to ride the rollercoaster!")

# Conditional/Comparison Operators :- (>, >=, <, <=, ==, !=)