# For Loop with Range function

print(range(1,11))
print("--------------")
for i in range(1,11): # not included 11, range from 1 to 10
    print(i)
print("--------------")
for i in range(1,11,3): # stepping with 3 and 11 not included, range from 1 to 10
    print(i)
print("--------------")
score = 0
for i in range(1,101): # not included 101, range from 1 to 100
    score = i + score
print(score)