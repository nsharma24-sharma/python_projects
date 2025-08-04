#calculator
#perform basic arithmetic operations
#using functions
# def add(a,b):
#     add=a+b
#     print("a+b:","=",add)
# def substract(a,b):
#     sub=a-b
#     print("a-b:","=",sub)
# def multiply(a,b):
#     multiply=a*b
#     print("a*b:","=",multiply)
# def divide(a,b):
#     divide=(a/b)
#     print("a/b:","=",divide)
# def modules(a,b):
#     modules=a%b
#     print("a%b:","=",modules)
# a=int(input("enter a:"))
# b=int(input("enter b:"))
# add(a,b)
# substract(a,b)
# multiply(a,b)
# divide(a,b)
# modules(a,b)

###game 1 
# #number guessing game
# import random #python's in-built modules , which helps in generating random numbers
# #random.randint(start, end)
# #start – the lowest possible number.

# #end – the highest possible number.
# def guess_game():
#     number=random.randint(1,100)#100 inclusive random.randint(a, b) is a function from Python’s built-in random module. 
#     #It returns a random integer between a and b, inclusive (including both a and b)
#     max_attempts=6
#     attempt=0

#     print("Welcome to Number Guessing Game!")
#     print("I'm thinking of a number between 1 to 100.")
#     print(f"You have {max_attempts} attempts.Let's begin!")

#     while attempt < max_attempts:
#         guess=int(input(f"\nAttempt {attempt+1}:Enter your guess:"))
#         attempt=attempt+1 #updates the attempt counter

#         if guess == number:
#             print("Correct! You guessed it in", attempt,"attempts.")
#             return
#         elif abs(guess-number)<=5:#If the guess is within 5 numbers of the actual answer, either above or below, this block runs.
#             print("You are close!","Try a bit higher."if guess<number else "Try a bit lower.")
#         elif guess<number:
#             print(" Too low!")
#         else:
#             print("Too high!")
#     print("\n You have run out of attempts!")
#     print("The correct number was:",number)
# guess_game()

### game 2
#hangman game

# import random

# def choose_word(level):
#     if level == "easy":
#         return random.choice(["cat", "dog", "hat", "car"]), "3-letter simple word"
#     elif level == "medium":
#         return random.choice(["apple", "table", "chair", "house"]), "5-letter common word"
#     elif level == "hard":
#         return random.choice(["python", "flower", "jungle", "planet"]), "6-letter harder word"
#     else:
#         return "code", "Default fallback word"

# def display_hangman(tries):
#     stages = [
#         """
#            ------
#            |    |
#            |    O
#            |   /|\\
#            |   / \\
#            |
#         """,
#         """
#            ------
#            |    |
#            |    O
#            |   /|\\
#            |   / 
#            |
#         """,
#         """
#            ------
#            |    |
#            |    O
#            |   /|\\
#            |   
#            |
#         """,
#         """
#            ------
#            |    |
#            |    O
#            |   /|
#            |   
#            |
#         """,
#         """
#            ------
#            |    |
#            |    O
#            |    |
#            |   
#            |
#         """,
#         """
#            ------
#            |    |
#            |    O
#            |    
#            |   
#            |
#         """,
#         """
#            ------
#            |    |
#            |    
#            |    
#            |   
#            |
#         """
#     ]
#     return stages[6 - tries]

# def hangman():
#     print("Choose difficulty: easy / medium / hard")
#     level = input("Enter level: ").lower()

#     word, hint = choose_word(level)
#     guessed = ["_"] * len(word)
#     tries = 6

#     print("\nWelcome to Hangman!")
#     print("Hint:", hint)

#     while tries > 0 and "_" in guessed:
#         print(display_hangman(tries))
#         print("Word: " + " ".join(guessed))
#         letter = input("Guess a letter: ")

#         if letter in word:
#             for i in range(len(word)):
#                 if word[i] == letter:
#                     guessed[i] = letter
#         else:
#             tries -= 1
#             print("Wrong! Tries left:", tries)

#     if "_" not in guessed:
#         print(display_hangman(tries))
#         print("You guessed the word:", word)
#         print("🎉 Congratulations, you won!")
#     else:
#         print(display_hangman(tries))
#         print("Game over! The word was:", word)


# hangman()


## game 3 rock, paper , scissors
# import random
# def play():
#     user=input("choose rock, paper or scissors:").lower()
#     comp=random.choice(["rock","paper","scissors"])
#     print("computer chose:",comp)

#     if user==comp:
#         print("It's a tie")
#     elif (user == "rock" and comp == "scissors") or (user == "scissors" and comp == "paper") or (user == "paper" and comp == "rock"):
#         print("You Won!" )

#     else:
#         print("You Lose!")
# play()


#3 dice rolling simulator
# import random

# def roll_dice():
#     return random.randint(1, 6)

# def play_dice_game():
#     user_score = 0
#     comp_score = 0

#     print("Welcome to Dice Game! Best of 3 rounds wins.")

#     for round_num in range(1, 4):
#         print(f"\n--- Round {round_num} ---")
#         input("Your turn! Press Enter to roll the dice...")
#         user_roll = roll_dice()
#         print("You rolled:", user_roll)

#         print("Computer's turn...")
#         comp_roll = roll_dice()
#         print("Computer rolled:", comp_roll)

#         if user_roll > comp_roll:
#             print("You win this round! ")
#             user_score += 1
#         elif user_roll < comp_roll:
#             print("Computer wins this round! ❌")
#             comp_score += 1
#         else:
#             print("It's a tie this round! ")

#     # Final result
#     print("\n Final Scores:")
#     print("You:", user_score)
#     print("Computer:", comp_score)

#     if user_score > comp_score:
#         print("Congratulations, You won the game!")
#     elif user_score < comp_score:
#         print(" Computer won the game! Better luck next time.")
#     else:
#         print(" It's a draw!")

# # Run the game
# play_dice_game()


## game of kbc
#create a program capable of displyaing questions to the users like kbc
# import random

# kbc_questions = [
#     "1. What is the capital of India?",
#     "2. Who is the current President of India?",
#     "3. Which planet is known as the Red Planet?",
#     "4. Who wrote the National Anthem of India?",
#     "5. Which is the largest ocean in the world?",
#     "6. Who was the first Prime Minister of India?",
#     "7. Which is the longest river in the world?",
#     "8. Who invented the light bulb?",
#     "9. What is the national animal of India?",
#     "10. Which festival is known as the Festival of Lights?",
#     "11. Who discovered gravity?",
#     "12. Which gas do plants absorb from the atmosphere?",
#     "13. What is the currency of Japan?",
#     "14. Who is known as the 'Master Blaster' in cricket?",
#     "15. Which is the smallest continent?",
#     "16. What is the boiling point of water?",
#     "17. In which year did India get independence?",
#     "18. What is the national flower of India?",
#     "19. Who is known as the Father of the Nation?",
#     "20. Which is the largest desert in the world?"
# ]
# question=random.sample(kbc_questions,5)#pick 5 random unique ques
# for q in question:
#     print("your kbc question is :")
#     print(q)


####secret code translator
# import random
# import string

# def encode_word(word):
#     if len(word)>=3:
#         word=word[1:]+ word[0]#remove 1st letter, append at end
#This line is used to move the first letter of a word to the end — and it's a very common Python trick using string slicing.
#creates a new word
#add 3 random characters at the start and end
#         rand_chars_start=''.join(random.choices(string.ascii_letters,k=3))
#         rand_chars_end=''.join(random.choices(string.ascii_letters,k=3))
#         return rand_chars_start + word + rand_chars_end
#     else:
#         return word[::-1]#reverse short string

# def decode_word(word):
#     if len(word)<3:
#         return word[::-1]
#     else:
#         #remove 3  characters from start and end
#         word=word[3:-3]
#         #move last letter to beginning
#         word=word[-1]+word[:-1]
#         return word
    
# message=input("enter your message:")
# mode=input("Type 'encode' to encode or'decode' to decode: ").lower()

# words=message.split()#splits the input sentence into individual words
# output=[]#creates an empty list to store the results

# for word in words:#goes to each word from the message one by one
#     if mode == 'encode':
#         output.append(encode_word(word))
#         #encodes the word using the encode_word() function and adds the result to the output list
#     elif mode == 'decode':
#         output.append(decode_word(word))
# #decodes the word using the decode_word( ) function and adds the result to the output list
#     else:
#      print("invalid mode")
#      break
#     print("Result:",''.join(output))  

#     ####KBC



# import random

# print("🎉 Welcome to Kaun Banega Crorepati! 🎉")
# print("You will be asked 5 questions. Each correct answer gives ₹10,000, and a wrong one deducts ₹5,000.")
# lifeline_used = False
# score = 0#initializing linelie and score

# questions = [
#     {
#         "question": "What is the capital of Australia?",
#         "options": ["A. Sydney", "B. Canberra", "C. Melbourne", "D. Perth"],
#         "answer": "B",
#         "fifty_fifty": ["B. Canberra", "C. Melbourne"]
#     },
#     {
#         "question": "Who invented the telephone?",
#         "options": ["A. Newton", "B. Einstein", "C. Alexander Graham Bell", "D. Edison"],
#         "answer": "C",
#         "fifty_fifty": ["C. Alexander Graham Bell", "D. Edison"]
#     },
#     {
#         "question": "Which element has the chemical symbol 'O'?",
#         "options": ["A. Gold", "B. Oxygen", "C. Osmium", "D. Zinc"],
#         "answer": "B",
#         "fifty_fifty": ["B. Oxygen", "C. Osmium"]
#     },
#     {
#         "question": "Who was the first woman Prime Minister of India?",
#         "options": ["A. Sarojini Naidu", "B. Indira Gandhi", "C. Pratibha Patil", "D. Sonia Gandhi"],
#         "answer": "B",
#         "fifty_fifty": ["A. Sarojini Naidu", "B. Indira Gandhi"]
#     },
#     {
#         "question": "Which is the largest mammal?",
#         "options": ["A. Elephant", "B. Blue Whale", "C. Giraffe", "D. Hippopotamus"],
#         "answer": "B",
#         "fifty_fifty": ["A. Elephant", "B. Blue Whale"]
#     },
#     {
#         "question": "What is H2O?",
#         "options": ["A. Hydrogen", "B. Oxygen", "C. Water", "D. Helium"],
#         "answer": "C",
#         "fifty_fifty": ["C. Water", "B. Oxygen"]
#     },
#     {
#         "question": "Who wrote the Harry Potter books?",
#         "options": ["A. J.R.R. Tolkien", "B. J.K. Rowling", "C. Dan Brown", "D. C.S. Lewis"],
#         "answer": "B",
#         "fifty_fifty": ["A. J.R.R. Tolkien", "B. J.K. Rowling"]
#     },
#     {
#         "question": "Which planet is closest to the Sun?",
#         "options": ["A. Venus", "B. Mercury", "C. Earth", "D. Mars"],
#         "answer": "B",
#         "fifty_fifty": ["A. Venus", "B. Mercury"]
#     },
#     {
#         "question": "In which year did India get independence?",
#         "options": ["A. 1942", "B. 1947", "C. 1950", "D. 1935"],
#         "answer": "B",
#         "fifty_fifty": ["B. 1947", "C. 1950"]
#     },
#     {
#         "question": "Which sport is Virat Kohli associated with?",
#         "options": ["A. Football", "B. Cricket", "C. Tennis", "D. Badminton"],
#         "answer": "B",
#         "fifty_fifty": ["B. Cricket", "D. Badminton"]
#     },
#     {
#         "question": "Taj Mahal is located in which city?",
#         "options": ["A. Delhi", "B. Agra", "C. Jaipur", "D. Mumbai"],
#         "answer": "B",
#         "fifty_fifty": ["B. Agra", "A. Delhi"]
#     },
#     {
#         "question": "Which is the longest river in the world?",
#         "options": ["A. Amazon", "B. Ganga", "C. Nile", "D. Yamuna"],
#         "answer": "C",
#         "fifty_fifty": ["A. Amazon", "C. Nile"]
#     },
#     {
#         "question": "Who painted the Mona Lisa?",
#         "options": ["A. Picasso", "B. Da Vinci", "C. Michelangelo", "D. Van Gogh"],
#         "answer": "B",
#         "fifty_fifty": ["B. Da Vinci", "C. Michelangelo"]
#     },
#     {
#         "question": "Which gas do plants absorb?",
#         "options": ["A. Oxygen", "B. Hydrogen", "C. Carbon Dioxide", "D. Nitrogen"],
#         "answer": "C",
#         "fifty_fifty": ["C. Carbon Dioxide", "D. Nitrogen"]
#     },
#     {
#         "question": "What is the currency of the USA?",
#         "options": ["A. Dollar", "B. Peso", "C. Euro", "D. Rupee"],
#         "answer": "A",
#         "fifty_fifty": ["A. Dollar", "C. Euro"]
#     },
#     {
#         "question": "Which is the smallest planet in the solar system?",
#         "options": ["A. Earth", "B. Mars", "C. Mercury", "D. Neptune"],
#         "answer": "C",
#         "fifty_fifty": ["C. Mercury", "A. Earth"]
#     },
#     {
#         "question": "How many continents are there?",
#         "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
#         "answer": "C",
#         "fifty_fifty": ["C. 7", "B. 6"]
#     },
#     {
#         "question": "Where is the Great Wall located?",
#         "options": ["A. Japan", "B. China", "C. India", "D. Mongolia"],
#         "answer": "B",
#         "fifty_fifty": ["B. China", "D. Mongolia"]
#     },
#     {
#         "question": "Which festival is known as the Festival of Colors?",
#         "options": ["A. Diwali", "B. Holi", "C. Eid", "D. Christmas"],
#         "answer": "B",
#         "fifty_fifty": ["B. Holi", "A. Diwali"]
#     },
#     {
#         "question": "Which organ pumps blood in the body?",
#         "options": ["A. Brain", "B. Lungs", "C. Heart", "D. Liver"],
#         "answer": "C",
#         "fifty_fifty": ["C. Heart", "A. Brain"]

#     },
#     {"question":"full form of ASAP?",
#      "options":["A. as soon as possible","B. as possible","C. as super as possible","D. not possible"],
#      "answer":"A",
#      "fifty_fifty": ["A. as soon as possible","C. as super as possible"]

#     }
# ]#each dictionary has question, option,answer,and fityfity

# selected_questions = random.sample(questions, 5)

# for i, q in enumerate(selected_questions):
#     print(f"\nQuestion {i+1}: {q['question']}")
    
#     use_lifeline = input("Do you want to use 50:50 lifeline? (yes/no): ").strip().lower()
    
#     if use_lifeline == 'yes' and not lifeline_used:
#         print("Options:", q['fifty_fifty'])
#         lifeline_used = True
#     else:
#         print("Options:", q['options']).

#     user_answer = input("Enter your answer (A/B/C/D): ").strip().upper()

#     if user_answer == q["answer"]:
#         print("✅ Correct!")
#         score += 10000
#     else:
#         print(f"❌ Wrong! The correct answer was: {q['answer']}")
#         score -= 5000

# print(f"\n🏁 Game Over! Your total winning is ₹{score}")


# ####random module 
# # The random module in Python is used to generate random numbers and perform random operations like shuffling, selecting items, etc. Here's a breakdown of the main functions (modules) inside random that you might use:

# # ✅ Common Functions in random module:
# # Function	What it Does	Example
# # random()	Returns a float between 0.0 and 1.0	random.random() → 0.6253
# # randint(a, b)	Returns a random integer from a to b (inclusive)	random.randint(1, 10) → 7
# # randrange(start, stop, step)	Returns a randomly selected number from a range	random.randrange(0, 10, 2) → 4
# # choice(seq)	Returns a random element from a list, tuple, or string	random.choice(['a','b','c']) → 'b'
# # sample(seq, k)	Returns a list of k unique elements from the sequence	random.sample([1,2,3,4], 2) → [2,4]
# # choices(seq, k=1)	Like choice, but allows duplicates	random.choices(['a','b'], k=3) → ['a','a','b']
# # shuffle(list)	Shuffles the list in-place (modifies it)	random.shuffle(my_list)
# # uniform(a, b)	Returns a random float between a and b	random.uniform(1.5, 2.5) → 2.03
# # seed(x)	Seeds the random number generator (makes results reproducible)	random.seed(10)

# # 🎯 Most Useful for KBC Game
# # random.sample() → to pick 5 different questions

# # random.choice() → if you want to pick 1 random element

# # random.shuffle() → to randomize order of questions or options



### snake, water gun game
import random
options=["snake","water","gun"]

#score trackig
user_score=0
computer_score=0

#numbers of rounds
rounds=5
print("Welcome to Snake,Water,Gun game")

for i in range(rounds):
    print(f"\nRound{i+1}")
    user=input("Choose snake, water or gun:").lower()
    computer=random.choice(options)

    print("Computer choose:", computer)

    if user==computer:
        print("It's a tie")
    elif(user=="snake" and computer=="water")or(user=="gun" and computer=="snake") or (user=="water" and computer=="gun"):
        print("you win in this round!")
        user_score+=1
    elif user in options:
        print("computer wins this round!")
        computer_score+=1
    else:
        print("Invalid input")
    
#final result
print("\n Final scores:")
print("You:", user_score)
print("Computer:", computer_score)

if user_score> computer_score:
    print("You win the game!")
elif user_score < computer_score:
    print("Computer won the game!")
else:
    print("It's a draw!")