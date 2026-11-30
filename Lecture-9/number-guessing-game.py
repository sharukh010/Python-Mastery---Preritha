import random 

number = random.randint(1,100)

guess = 0 
trys = 7 

while guess != number: 
    print(f"{trys} trys left..")
    guess = int(input("Guess the number: "))
    trys -= 1
    if trys == 0: 
        break 
    if guess < number: 
        print("Low")
    elif guess > number: 
        print("High")
else: 
    print("Congrats, you guess is correct..")

if trys == 0: 
    print("Your out of trys..")
    print(f"The number is {number}")