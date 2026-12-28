numbers = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
]
rows = len(numbers)
cols = len(numbers[0])

for row in range(rows): 
    total = 0 # resetting to avoid previous row sum 
    for col in range(cols): 
        total += numbers[row][col]
    print(f"Row-{row+1} sum: {total}")