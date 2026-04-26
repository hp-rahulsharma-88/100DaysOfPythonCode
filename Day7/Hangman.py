#import random
from random import choice
word_list = ["aardvark","baboon","camel"]

lives = 6
chosen_word = choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters = [] # Empty List outside while loop to keep values unchanged
while not game_over: # while True
    guess = input("Guess a letter: ").lower()

    if guess in correct_letters:
        print(f"You have already guessed {guess} letter!")

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter) # c a m e l
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)

    if guess not in chosen_word:
        lives -= 1
        print("Wrong guess, You lose the life!")
        print("Remaining Lives you have: ", lives)
        if lives == 0:
            game_over = True
            print("You Lose!")

    if "_" not in display:
        game_over = True
        print("You win!")
