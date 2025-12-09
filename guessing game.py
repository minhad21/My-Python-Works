# guessing game 

''' input number nibo
    random number nibo 
    input = random hoi taile you won naile you lost

'''
from random import randint
for x in range(1,6):
 guess = int(input("choose between 1 to 5 = "))
 random = randint(1,5)
 if guess == random:
    print("you won")
 else:
    print("you lost")
    print("radnom number was = ",random)