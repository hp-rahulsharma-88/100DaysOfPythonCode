def function_1(text):
    return text + " " + text

def function_2(text):
    return text.title()

output_1 = function_1("Hello WORLD")
print(output_1)

output_2 = function_2(output_1)
print(output_2)

output_3 = function_2(function_1("RAHUL WORLD"))
print(output_3)

