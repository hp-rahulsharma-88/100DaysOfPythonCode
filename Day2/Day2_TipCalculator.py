print("Welcome to the Tip Calculator!")
Bill = float(input("What is the Total Bill of Tip? $")) #Converting Str to Float
Tip = int(input("How much Tip % would you like to give? 10, 12 OR 15 : ")) #Converting Str to Int
person_count = int(input("How many people to split the bill? ")) #Converting Str to Int
Total_Bill = (Bill * (Tip/100) + Bill)
each_person_bill = Total_Bill/person_count
print("Each person should pay $"+str(each_person_bill))
print("Each person should pay $"+str(round(each_person_bill,2)))
