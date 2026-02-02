import random

print("Guess the number from 1-100\n enter number from 1-100 ")
computer=random.randint(1,100)
guess=0
while True:
    user=int(input("enter your guess which is 1-100: "))
    guess+=1
    if user == computer:
        print("You guessed it in", guess,"guess(es)")
        break
    elif user>computer:
        print("Your guess was too high")

    elif user<computer:
        print("your guess was too small")
    else:
        print("invalid input")
