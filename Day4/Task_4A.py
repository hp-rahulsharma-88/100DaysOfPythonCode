# Randomisation
import random
import My_Module
random_Integer_number = random.randint(1, 22) #inclusive 1 and 22 both
print("Random integer number using randint method between 1 and 22 is : " + str(random_Integer_number))
print("My Module Number is : "+str(My_Module.my_module_number))

random_number = random.random() #inclusive 0 but not inclusive 1 (Decimal Numbers)
print("Random Decimal Number using random method between 0 and 1 is : "+str(random_number))

random_floating_number = random.uniform(1, 99) #inclusive 1 and 99 both (Decimal Numbers)
print("Random Floating Number using uniform method between 1 and 99 is : "+str(random_floating_number))

coin = random.randint(0, 1)
if coin == 1:
    print("Heads")
else:
    print("Tails")

