print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."/` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************
''')
print('''Welcome to Treasure Island.
Your mission is to find the treasure.''')
direction = input('In which direction you want to go? "Left" or "Right"?\n').lower()
if direction == "left":
    activity = input('What activity do you want to do? "Swim" or "Wait"?\n').lower()
    if activity == "wait":
        door = input('Which color door you want to open? "Red" or "Yellow" or "Blue"?\n').lower()
        if door == "red":
            print('The door you are opening is red...Game Over!!')
        elif door == "yellow":
            print('The door you are opening is yellow...You win the Game')
        elif door == "blue":
            print('The door you are opening is blue...Game Over!1')
        else:
            print("Wrong door selected...GAME OVER!!")
    else:
        print("Game Over...as you got attacked by crocodiles.")
else:
    print("Sorry, Game Over as you fall into a hole...")