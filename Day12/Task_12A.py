# Local Scope and Global Scope

val1 = 22
val2 = 27

def my_value():
    val1=29
    print(val1)
    print(val2)

my_value()
print(val1)
print(val2)

def function1():
    def function2():
        print("Hello World")

    function2()

function1()