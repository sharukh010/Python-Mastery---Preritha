target = int(input("Enter your savings Target: "))
savings = [] 
day = 1 

while True: 
    today_saving = int(input(f"Enter Day-{day} savings: "))
    savings.append(today_saving)
    if sum(savings) >= target: 
        print(f"Reached target in {day} Days")
        break 
    day += 1 