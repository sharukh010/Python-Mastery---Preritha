"""
user is going to enter 
n <- number values he wants to enter 
1
4
5
6
<- n numbers we need to take them one at a time and add it to the total 

-1 <- kill switch - to stop the sum process 
whenever this kill switch is triggered don't print total directly print program ended 
"""

n = int(input("Number of values: "))
current_value_count = 0 
total = 0 


while current_value_count < n: 
    number = int(input("Enter a number: "))
    if number == -1: 
        break 
    total += number 
    current_value_count += 1 
else: 
    print(f"Total: {total}")

print("Program Ended")