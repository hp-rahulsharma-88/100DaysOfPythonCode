progremming_dicitionary = {
    "Bug": "Prevents a program to running as expected.",
    123: "Apple"
}

print(progremming_dicitionary)
print(progremming_dicitionary["Bug"])
print(progremming_dicitionary[123])

progremming_dicitionary["Loop"] = "doing something again and again." # Append another Key and Value
print(progremming_dicitionary)
# progremming_dicitionary = {} # Empty Dicitionary
# print(progremming_dicitionary)
progremming_dicitionary["Loop"] = "repeatedally doing something again and again." # Edit the value of a Key
print(progremming_dicitionary)

for key in progremming_dicitionary: # iterating in dictionary
    print(key) # gives key
    print(progremming_dicitionary[key]) # gives value of Key
