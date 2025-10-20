"""
Filename: trivia_game.py
Author: <Santamaria, Oliver>
Created: <9/11/2025>
Instructor: Holtslander
"""

score = 0
correct = 0
print("Welcome to the random trivia game!\n"
      "You will be presented with a series of random trivia questions I got from google.\n"
      "Each question you answer correctly is worth two points while each question you answer incorrectly takes one point"
      " so answer carefully.\n"
      "Hard questions will appear after every second question, they are worth four points. Getting them"
      " incorrect will still take one point \n"
      "Please answer each question as one word and try not to make any spelling mistakes.\n"
      "Good luck!\n")

q1 = input("What is the name for the plastic or metal tube on the end of a shoelace?\n").lower()
if q1 == "aglet":
    print("Correct! You have been awarded 2 points.\n")
    score += 2
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

q2 = input("What is the official animal of Scotland?\n").lower()
if q2 == "unicorn":
    print("Correct! You have been awarded 2 points.\n")
    score += 2
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1
print("Hard question incoming!\n")
q3 = input("What is the capital city of Mongolia?\n").lower()
if q3 == "ulaanbaatar":
    print("Correct! You have been awarded 4 points.\n")
    score += 4
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

q4 = input("What do you call a group of fish?\n").lower()
if q4 == "school":
    print("Correct! You have been awarded 2 points.\n")
    score += 2
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

q5 = input("What year was the very first model of the iPhone released?\n").lower()
if q5 == "2007":
    print("Correct! You have been awarded 2 points.\n")
    score += 2
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1
print("Hard question incoming!\n")
q6 = input("What is the scientific term for the “little brain” at the base of the brain that coordinates movement and balance?\n").lower()
if q6 == "cerebellum":
    print("Correct! You have been awarded 4 points.\n")
    score += 4
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

q7 = input("What animal is known to laugh and has been proven to have a sense of humor?\n").lower()
if q7 == "rats":
    print("Correct! You have been awarded 2 points.\n")
    score += 2
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

q8 = input("How many faces does a Dodecahedron have?\n").lower()
if q8 == "12":
    print("Correct! You have been awarded 2 points.\n")
    score += 2
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

print("Hard question incoming!\n")
q9 = input("About what percent of the population is left-handed?\n").lower()
if q9 == "10%   ":
    print("Correct! You have been awarded 4 points.\n")
    score += 4
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1

print("Super Hard question incoming!\n"
      "you will be awarded 8 points if you get this right!\n")
q10 = input("What is the name of the small, flightless bird from New Zealand that became extinct about 500 years ago? \n").lower()
if q10 == "moa":
    print("Correct! You have been awarded 8 points.\n")
    score += 8
    correct = correct + 1
else:
    print("Incorrect! 1 point taken.\n")
    if score >0:
        score = score - 1
print(f"Woohoo you made it to the end. You got {correct} questions correct with a score of {score}.\n"
      f"Thank you for playing!")