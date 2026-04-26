print(3+4)
print(5-2)
print(5*3)
print(6/3)
print(type(6/3)) # Float
print(6//3) # Int
print(type(6//3))
print(2**4) # Exponent

#PEMDASLR
print(3*3+3/3-3) # 7
print(3*(3+3)/3-3) # 3

height = 1.65
weight = 84

# bmi is equal to the person's weight divided by the person's height squared.
bmi = weight/(height**2)
print("Body Mass Index of given height and weight is : "+str(bmi))
print("Body Mass Index of given height and weight is : "+str(int(bmi))) # removing the digits after decimal
print("Body Mass Index of given height and weight is : "+str(round(bmi))) # Rounding
print("Body Mass Index of given height and weight is : "+str(round(bmi,2))) # Rounding to specific digits

height = 1.65
score = 84
is_winning = True
print(f"Your height is {height} and score is {score} and is_winning is {is_winning}")

score+=1 # score = score + 1
print(f"Now your score is {score}")

score-=5 # score = score - 5
print(f"Now your score is {score}")