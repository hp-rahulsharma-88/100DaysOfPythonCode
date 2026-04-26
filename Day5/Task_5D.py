for i in range(1,101): # not included 101, range from 1 to 100
    if(i%3==0 and i%5==0): # % gives remainder
        print("FizzBuzz")
    elif(i%5==0):
        print("Buzz")
    elif(i%3==0):
        print("Fizz")
    else:
        print(i)