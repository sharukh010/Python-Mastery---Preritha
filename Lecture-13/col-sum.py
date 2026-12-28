numbers = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
]
rows = len(numbers)
cols = len(numbers[0])

for col in range(cols): 
    total = 0 # resetting the total to avoid carrying previous col sum
    for row in range(rows): 
        total += numbers[row][col]
    print(f"Column-{col+1} sum: {total}")