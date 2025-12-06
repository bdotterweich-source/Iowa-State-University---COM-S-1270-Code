import random 

luckyNumber = random.randint(1,100)
guess = int(input("Guess the correct number: "))

while guess != luckyNumber: 
    if guess > luckyNumber:
        print("Too high!")
        guess = int(input("Guess the correct number: "))
    elif guess < luckyNumber: 
        print("Too Low!")
        guess = int(input("Guess the correct number: "))
    else: 
        break

print("You guessed right!")