print("Welcome to Python Pizza Deliveries!")
size = input("What size of pizza do you want? S, M or L: ")
papporani = input("Do you want papporani? Y or N: ")
extra_cheeze = input("Do you want extra cheeze? Y or N: ")
bill = 0
if size == "S":
    bill += 10
elif size == "M":
    bill += 15
elif size == "L":
    bill += 20
else:
    print("Sorry, please enter S, M, or L")

if papporani == "Y":
    if size == "S":
        bill += 2
    elif size == "M":
        bill += 3
    else:
        bill += 4

if extra_cheeze == "Y":
    if size == "S":
        bill += 4
    elif size == "M":
        bill += 7
    else:
        bill += 8

print(f"Your final bill would be ${bill}.")