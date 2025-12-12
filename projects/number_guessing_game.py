import random


number= random.randint(1,100)
attemt = 0


while True:
    guess = int(input('guess the number b/w 1 to 100 : '))
    attemt += 1

    if guess < number:
        print("Too low! try again")
    elif guess > number:
        print("Too high! try again")
    else:
        print(f"correct! you guessed it in {attemt} tries")
        break