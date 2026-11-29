import random

questions = (
    "What is the capital city of South Africa's legislative branch?",
    "Which planet in our solar system has the most moons?",
    "How many keys are on a standard full-size piano?",
    "Which ocean is the largest and deepest on Earth?",
    "Who wrote the play Romeo and Juliet?",
    "What is the national currency of Japan?",
    "Which metal is liquid at standard room temperature?",
    "In standard football (soccer), how many players from one team are on the pitch at a time?",
    "Which country is home to Table Mountain?",
    "What does 'HTTP' stand for in web addresses?",
    "What is the chemical symbol for gold?",
    "What is the powerhouse of the cell?",
    "What is the value of 12 x 12?",
    "Which gas do plants absorb from the atmosphere during photosynthesis?",
    "What is the square root of 225?",
    "Which force keeps planets in orbit around the Sun?",
    "What is the boiling point of pure water at sea level in Celsius?",
    "How many sides does a hexagon have?",
    "What is the hardest natural mineral on the Mohs scale?",
    "In basic electrical circuits, what is the unit of electrical resistance?",
    "Which continent has the largest land area?",
    "Which river is traditionally recognized as the longest in Africa?",
    "In Python, which keyword is used to define a function?",
    "What does len([10, 20, 30, 40]) return in Python?",
    "Which data structure in Python uses key-value pairs?",
    "In Git, which command stages changed files for a commit?",
    "How many official languages does South Africa currently recognize?",
    "What is the capital city of Canada?",
    "Which HTML tag creates a hyperlink?",
    "What is 25% of 200?",)

options = (
    ("A. Pretoria", "B. Cape Town", "C. Bloemfontein", "D. Johannesburg"),
    ("A. Mars", "B. Venus", "C. Saturn", "D. Mercury"),
    ("A. 76", "B. 84", "C. 88", "D. 92"),
    ("A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean"),
    ("A. Charles Dickens", "B. William Shakespeare", "C. George Orwell", "D. Jane Austen"),
    ("A. Won", "B. Yuan", "C. Yen", "D. Ringgit"),
    ("A. Aluminum", "B. Mercury", "C. Zinc", "D. Lead"),
    ("A. 9", "B. 10", "C. 11", "D. 12"),
    ("A. Namibia", "B. Kenya", "C. South Africa", "D. Botswana"),
    (
        "A. HyperText Transfer Protocol",
        "B. High Transmission Text Process",
        "C. Hyperlink Terminal Transfer Program",
        "D. Host Transfer Type Protocol",
    ),
    ("A. Go", "B. Gd", "C. Au", "D. Ag"),
    ("A. Ribosome", "B. Nucleus", "C. Mitochondrion", "D. Golgi apparatus"),
    ("A. 124", "B. 144", "C. 148", "D. 156"),
    ("A. Oxygen", "B. Nitrogen", "C. Carbon dioxide", "D. Hydrogen"),
    ("A. 13", "B. 14", "C. 15", "D. 16"),
    ("A. Magnetism", "B. Friction", "C. Gravity", "D. Tension"),
    ("A. 90°C", "B. 95°C", "C. 100°C", "D. 110°C"),
    ("A. 5", "B. 6", "C. 7", "D. 8"),
    ("A. Quartz", "B. Topaz", "C. Corundum", "D. Diamond"),
    ("A. Volt", "B. Ampere", "C. Ohm", "D. Watt"),
    ("A. Africa", "B. North America", "C. Asia", "D. Europe"),
    ("A. Congo River", "B. Zambezi River", "C. Nile River", "D. Orange River"),
    ("A. func", "B. def", "C. function", "D. define"),
    ("A. 3", "B. 4", "C. 40", "D. 100"),
    ("A. List", "B. Tuple", "C. Dictionary", "D. Set"),
    ("A. git push", "B. git add", "C. git status", "D. git clone"),
    ("A. 7", "B. 9", "C. 11", "D. 12"),
    ("A. Toronto", "B. Vancouver", "C. Ottawa", "D. Montreal"),
    ("A. <link>", "B. <a>", "C. <href>", "D. <url>"),
    ("A. 25", "B. 40", "C. 50", "D. 75"),)

answers = (
    "B", "C", "C", "D", "B",
    "C", "B", "C", "C", "A",
    "C", "C", "B", "C", "C",
    "C", "C", "B", "D", "C",
    "C", "C", "B", "B", "C",
    "B", "D", "C", "B", "C",)
guesses = []
score = 0
question_num = 0

chosen = random.sample(range(len(questions)), 8)

for question_num in chosen:
   print("--------------------")
   print(questions[question_num])
   for option in options[question_num]:
       print(option)

   guess = input("Enter (A, B, C, D): ").upper()
   guesses.append(guess)
 
   if guess == answers[question_num]:
      score += 1
      print("CORRECT!")
   else:
      print("Incorrect")
      print(f"{answers[question_num]} is the correct answer. ")

print("===================")
print("      RESULTS      ")
print("===================")

print("answers: ", end="")
for question_num in chosen:
    print(answers[question_num], end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(chosen) * 100)
print(f"Your score is: {score}%. ")

while True:
 play_again = input("Do you want to play again (Y/N): ").upper()
 if play_again == "N":
   print("Thank You for playing! ")
   break 