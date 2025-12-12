import random


subjects = [
    "shahrukh khan",
    "virat kohli",
    "nirmal sitaraman",
    "narendra modi",
    "A mumbai cat",
    "group of monkeys",
    "auto rikshow driver"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on"
    "orders",
    "celebrates"
]

places = [
    "red fort",
    "in mumbai local train",
    "during ipl train",
    "inside parliament",
    "a plate of samasa",
    "at ganga ghat",
    "at india gate"
]



while True:
    subject =  random.choice(subjects)
    action =  random.choice(actions)
    place =  random.choice(places)

    headline = f"Breaking News:{subject} {action} {place}"
    print("\n" + headline)

    user_Input = input("\n do you want to genrate a headline ? say (yes/no) : ").strip().lower()

    if user_Input == "no":
        break

print("Thanks for using  the Fake News Genrater. have a fun day")