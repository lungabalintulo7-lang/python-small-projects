# Generate a 4 color random code
# Make the user guess the code
# Compare the guess
#Tie the game together

import random

COLOURS = ["R", "G", "B", "Y", "W", "O", "P"]
TRIES = 10
CODE_LENGTH = 4

def generate_code():
    code = []

    for _ in range(CODE_LENGTH):
      colour = random.choice(COLOURS)
      code.append(colour)
    return code

def guess_code():
    
    while True:
        guess = input("Enter your guess (4 letters from R, G, B, Y, W, O, P): ").upper().split(" ")

        if len(guess) != CODE_LENGTH:
          print(f"Please enter exactly {CODE_LENGTH} colours.")
          continue

        for colour in guess:
            if colour not in COLOURS:
                print(f"{colour} is not a valid colour. Please choose from R, G, B, Y, W, O, P.")
                break
        else:
           break
    
    return guess

def compare_codes(guess, real_code):
    colour_count = {}
    correct_position = 0
    incorrect_position = 0

    for colour in real_code:
        if colour not in colour_count:
            colour_count[colour] = 0
        colour_count[colour] += 1

    for guess_colour, real_colour in zip(guess, real_code):
        if guess_colour == real_colour:
            correct_position += 1
            colour_count[guess_colour] -= 1

    for guess_colour, real_colour in zip(guess, real_code):
        if guess_colour != real_colour and colour_count.get(guess_colour, 0) > 0:
            incorrect_position += 1
            colour_count[guess_colour] -= 1

    return correct_position, incorrect_position

def game():
    print(f"Welcome to the Code Guessing Game!You have {TRIES} tries to guess the code.")
    print(f"The code consists of {CODE_LENGTH} colours, chosen from R, G, B, Y, W, O, P.")
    code = generate_code()
    for attempts in range(1, TRIES + 1):
        guess = guess_code()
        correct_position, incorrect_position = compare_codes(guess, code)

        if correct_position == CODE_LENGTH:
            print(f"Congratulations! You've guessed the code in {attempts} attempts.")
            break
         
        print(f"Correct Position: {correct_position} | Incorrect Position: {incorrect_position}")

    else:
        print("You ran out of tries, the code was:", *code) 

if __name__ == "__main__":
    game()
