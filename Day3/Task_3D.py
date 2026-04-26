print("Welcome to Python Pizza Deliveries!")
size = input("What size of pizza do you want? S, M or L: ")
papporani = input("Do you want papporani? Y or N: ")
extra_cheeze = input("Do you want extra cheeze? Y or N: ")
bill = 0
if size == "S":
    bill += 10
    if papporani == "Y" and extra_cheeze == "Y":
        bill = bill + 4 + 3
    if papporani == "Y" and extra_cheeze == "N":
        bill = bill + 4
    if papporani == "N" and extra_cheeze == "Y":
        bill = bill + 3

    print(f"Your final bill is ${bill}")

if size == "M":
    bill += 15
    if papporani == "Y" and extra_cheeze == "Y":
        bill = bill + 6 + 5
    if papporani == "Y" and extra_cheeze == "N":
        bill = bill + 6
    if papporani == "N" and extra_cheeze == "Y":
        bill = bill + 5

    print(f"Your final bill is ${bill}")

if size == "L":
    bill += 20
    if papporani == "Y" and extra_cheeze == "Y":
        bill = bill + 8 + 7
    if papporani == "Y" and extra_cheeze == "N":
        bill = bill + 8
    if papporani == "N" and extra_cheeze == "Y":
        bill = bill + 7

    print(f"Your final bill is ${bill}")
