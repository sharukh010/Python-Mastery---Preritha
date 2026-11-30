n = 10 
# initalization -> starting point of a loop 
current_number = 0 
total = 0 
    # opposite of stopping 
while current_number <= n: 
    total = total + current_number 
    #updatation 
    current_number += 1 
    if current_number == 5: 
        break 
else: 
    # else will not be triggered because of break statement 
    print(current_number)
print(f"Total: {total}")