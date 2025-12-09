"""
workflow :
input from user(rock,paper,scissor)
computer choice random
result print

logic:
A-rock
  rock - rock = tie
  rock - paper = paper win
  rock - scissor = rock win

B-paper
 paper - paper = tie
 paper - rock = paper win
 paper - scissor = scissor win

C-scissor
scissor - scissor = tie
scissor - rock = rock win
scissor - paper = scissor win

"""

import random

item = ["rock","paper","scissor"]

user = input("enter your move = ")
computer = random.choice(item)

print(f"user choice = {user}")
print(f"computer choice = {computer}")

if user == computer:
    print("match tie!!")

elif user == "rock":
    if computer == "paper":
      print("paper covers rock.computer win")
    else:
       print("rock smashes scissor.you win")

elif user == "paper":
   if computer == "rock":
      print("paper cover rock.you win")
   else:
      print("scissor cut paper.computer win")

elif user == "scissor":
   if computer == "rock":
      print("rock smashes scissor.computer win")
   else:
      print("scissor cut paper.you win")