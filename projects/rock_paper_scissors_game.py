import random

options = ["rock", "paper", "scissors"]

user_score = 0
comp_score = 0

rounds = 3
print("Rock Paper Scissors - Best of 3\n")

for r in range(1, rounds+1):
    print(f"\n round {r}")
    user = input("Choose rock/paper/scissors : ").lower()

    if user not in options:
        print("invalid option, try again")
        continue
    comp = random.choice(options)
    print(f"computer choose : {comp}")

    if user==comp:
        print("it is draw")

    elif(user == "rock" and comp== "scissors") or \
        (user == "paper" and comp == "rock") or \
        (user == "scissors" and comp == "paper"):

        print("you win this round!")
        user_score += 1
    
    else:
        print("computer win this round!")

print("\n Final Results:")
print(f"Your Score: {user_score} | Computer Score: {comp_score}")


if user_score > comp_score:
    print("you are the winner !")
elif comp_score > user_score:
    print("computer is winner")
else:
    print("it's a Tie")