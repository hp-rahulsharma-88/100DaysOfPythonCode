# Who will pay the bill
import random
friends = ["Rahul", "AC", "Kumud", "Tejas"]

# 1st Option

length_of_list = len(friends)
random_number = random.randint(0,length_of_list-1)
print(random_number)
print((friends[random_number]) + " will pay the bill...using randint method.")

# 2nd Option is to use "choice" method

print((random.choice(friends)) + " will pay the bill...using choice method.")

