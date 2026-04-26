# len(12345) - TypeError: object of type 'int' has no len()
print(type("Hello World"))
print(type(12345))
print(type(123.456))
print(type(True))

print("123"+"456")
print(int("123")+int("456"))

int()
float()
str()
bool()

username=input("Please enter your name: ")
length=len(username)
print(f"Number of characters in given name is : {length}")
print("Number of characters in given name is : " + str(length))

# print(len(12346))  - TypeError: object of type 'int' has no len()
