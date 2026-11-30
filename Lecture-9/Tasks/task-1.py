correct_pin = "4567"
attempts = 3

while attempts > 0:
    enter_pin = input("Enter your ATM pin: ")
    if enter_pin == correct_pin:
        print("PIN verified correctly!!")
        print("Welcome to your account!")
        break
    elif len(enter_pin) != 4: 
        print("Pin length should be 4")
    elif int(enter_pin) < 0: 
        print("Pin cannot be negative")
    attempts -=1
    if attempts > 0:
        print("Wrong PIN... Try again!")
        print(f"You have {attempts} attempts left!!")
else:
    print("Your account has been temporarily locked...")