# List - Contains items/values of different data types
diff_values = ["UP", "MP", "Delhi", "HP",True, 123, 123.789]
print(diff_values)
print(diff_values[0]) # from beginning
print(diff_values[1])
print(diff_values[-1]) # from end
print(diff_values[-2])
diff_values.append("UK")
diff_values.append(2201)
print(diff_values)
diff_values.extend(["Karnataka",512,2910.291])
print(diff_values)
diff_values.remove("UP")
print(diff_values)
diff_values[0] = "MMPP"
diff_values[4] = 345
print(diff_values)
length_list = len(diff_values)
print(f"Length of given list is : {length_list}")
