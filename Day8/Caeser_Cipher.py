# fruits = ["apple", "banana", "cherry"]
# print(fruits.index("cherry")) gives index number as an integer
# print(fruits.index("apple"))
alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','w','x','y','z']


# hello, 2
def encrypt(original_text, shift_amount):
    encoded_text = "" #j
    for letter in original_text:

        if letter not in alphabet:
            letter +=encoded_text
        else:
            shifted_position = alphabet.index(letter) + shift_amount #7 + 2 = 9

            shifted_position = shifted_position % len(alphabet)  # 0 to 25 (9%25 = 9)
            encoded_text += alphabet[shifted_position] #j
    print(f"Here is the encoded result: {encoded_text}")
#
def decrypt(original_text, shift_amount):
    decoded_text = ""
    for letter in original_text:

        if letter not in alphabet:
            letter +=decoded_text
        else:
            shifted_position = alphabet.index(letter) - shift_amount

            shifted_position = shifted_position % len(alphabet)
            decoded_text += alphabet[shifted_position]
    print(f"Here is the decoded result: {decoded_text}")


def caesar(original_text, shift_amount, encode_or_decode):
    if encode_or_decode == "encode":
        encrypt(original_text, shift_amount)
    else:
        decrypt(original_text, shift_amount)

should_continue = True

while should_continue:

    direction = input("Type 'encode' to encrypt or 'decode' to decrypt\n").lower()
    text = input("Type your message\n").lower()
    shift = int(input("Type the shift number\n"))

    caesar(original_text=text,shift_amount=shift,encode_or_decode=direction)

    print("If you want to continue, type 'yes' or for discontinue, type 'no'\n")
    continue_or_not = input("Type 'yes' or 'no' to continue\n").lower()
    if continue_or_not == "no":
        should_continue = False
        print("Game is over!!")
