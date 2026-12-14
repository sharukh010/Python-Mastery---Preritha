names = ["Alex","Bob","Charlie","David"]
ages = [13,14,15,16]
grades = [8,8,9,9]

# I need the following output
"""
==================
Name: <name> 
Age: <age> 
Grade: <grade> 
==================
"""

# using indexes 
# print(names[i],ages[i],grade[i])

for name,age,grade in zip(names,ages,grades): 
    print("="*20)
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Grade: {grade}")
    print("="*20)

print(list(zip(names,ages,grades)))