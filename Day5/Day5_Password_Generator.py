import random
letters = ['a','b','c','d','e','f']
numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
symbols = ['!','#','$','%','^','&','*']
password = [] # empty list

print("Welcome to the pypassword generator!!")
Letter_count = int(input("How many letters do you want in your password??\n"))
Number_count = int(input("How many numbers do you want in your password??\n"))
Symbol_count = int(input("How many symbols do you want in your password??\n"))

l1 = len(letters)
l2 = len(numbers)
l3 = len(symbols)

for i in letters:
    if Letter_count >= 1:
        random_letter = random.randint(0,l1-1)
        password.append(letters[random_letter])
        Letter_count = Letter_count - 1

for i in numbers:
    if Number_count >= 1:
        random_number = random.randint(0,l2-1)
        password.append(numbers[random_number])
        Number_count = Number_count - 1

for i in symbols:
    if Symbol_count >= 1:
        random_symbol = random.randint(0,l3-1)
        password.append(symbols[random_symbol])
        Symbol_count = Symbol_count - 1

print(password)
random.shuffle(password)
# pwd_string = "".join(str(x) for x in password)

pwd = "" # blank string
for char in password:
    pwd += str(char)
print("Your generated new password is : "+str(pwd))



