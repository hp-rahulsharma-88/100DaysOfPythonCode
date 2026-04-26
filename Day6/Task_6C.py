print("-------------------------")
i=5
while i > 0:
    print(i)
    i-=1
print("-------------------------")
i = 1
while i < 6:
    print(i)
    if i == 3:
        break  # Exit loop when i is 3
    i += 1
# Output: 1, 2, 3
print("--------------")
i = 0
while i < 6:
    i += 1
    if i == 3:
        continue  # Skip the print statement for i == 3
    print(i)
# Output: 1, 2, 4, 5, 6
print("--------------")
count = 0
while count < 3:
    print(f"Count is {count}")
    count += 1
else:
    print("Loop finished normally.")
# Output: Count is 0, Count is 1, Count is 2, Loop finished normally.