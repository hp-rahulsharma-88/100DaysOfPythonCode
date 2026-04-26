print(list(range(5))) # passing range in a list - starting by default from 0 to 4
print(list(range(5, 0, -1))) # stepping 1 from last
print(list(range(5, 0, -2))) # stepping 2 from last
print(list(range(1, 7)))
print(list(range(1, 7, 2)))

for i in range(1, 7, 2):
    print(i)

print("-------------------------")
ele = range(10)[0] # starting from 0 by default to 9 and index position is 0
print("First element at 0th index:", ele)

ele = range(10)[-1] # starting from 0 by default to 9 and index position is last (-1)
print("\nLast element:", ele)

ele = range(10)[-2] # starting from 0 by default to 9 and index position is second last (-2)
print("\nSecond Last element:", ele)

ele = range(10)[4]
print("\nFifth element at index 4th position:", ele)