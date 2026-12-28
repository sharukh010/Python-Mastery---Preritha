numbers = [
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],
]

# number of rows 
# print(len(numbers)) # 3 
# print(len(numbers[0])) # 4

# lets try to acess 6 
# print(numbers[1][1])


# using loops to iterate over 2d list (without index)
# for row in numbers: # rows 
#     for col in row: # cols 
#         print(col,end=" ")
#     print() # moves your curser to next line 


"""
outer loop iteration-1: 
row = [1,2,3,4]
inner loop iteration-1: 
col = 1
o/p:
1 
inner loop iteration-2: 
col = 2
o/p:
1 2 
inner loop iteration-3: 
col = 3
o/p:
1 2 3 
inner loop iteration-4: 
col = 4 
o/p:
1 2 3 4 
print() <- move to next line 
o/p:
1 2 3 4 

outer loop iteration-2: 
row = [5,6,7,8]
inner loop iteration-1: 
col = 5 
o/p:
1 2 3 4 
5 
inner loop iteration-2: 
col = 6 
o/p:
1 2 3 4
5 6 
inner loop iteration-3: 
col = 7 
o/p: 
1 2 3 4 
5 6 7 
inner loop iteration-4: 
col = 8 
o/p: 
1 2 3 4
5 6 7 8 

outer loop iteration-3: # last 
row = [9,10,11,12]
inner loop iteration-1: 
col = 9 
o/p: 
1 2 3 4 
5 6 7 8 
9 
inner loop iteration-2: 
col = 10 
o/p: 
1 2 3 4 
5 6 7 8 
9 10 
inner loop iteration-3: 
col = 11 
o/p: 
1 2 3 4 
5 6 7 8 
9 10 11 
inner loop iteration-4: 
col = 12 
o/p: 
1 2 3 4 
5 6 7 8 
9 10 11 12

"""

rows = len(numbers) # number of rows 
cols = len(numbers[0]) # number of cols 

# iterating 2d list with indexes 
for row in range(rows): # generating row indexes (0,1,2)
    for col in range(cols): # generating col indexes (0,1,2,3)
        print(numbers[row][col],end=" ")
    print() 

"""
rows = 3 
cols = 4 
range(rows)->(0,1,2)
range(cols)->(0,1,2,3)
outer-loop iteration-1: 
row = 0 
inner-loop iteration-1: 
col = 0 
o/p: 
1 
inner-loop iteration-2: 
col = 1 
o/p: 
1 2 
inner-loop iteration-3: 
col = 2 
o/p: 
1 2 3 
inner-loop iteration-4: 
col = 3 
o/p: 
1 2 3 4 

outer-loop iteration-2: 
row = 1 
inner-loop iteration-1: 
col = 0 
o/p: 
1 2 3 4 
5 
inner-loop iteration-2: 
col = 1 
o/p: 
1 2 3 4 
5 6 
inner-loop iteration-3: 
col = 2 
o/p: 
1 2 3 4 
5 6 7 
inner-loop iteration-4: 
col = 3 
o/p: 
1 2 3 4 
5 6 7 8 

outer-loop iteration-3: 
row = 2
inner-loop iteration-1: 
col = 0 
o/p: 
1 2 3 4 
5 6 7 8 
9 
inner-loop iteration-2: 
col = 1 
o/p: 
1 2 3 4 
5 6 7 8
9 10  
inner-loop iteration-3: 
col = 2 
o/p: 
1 2 3 4 
5 6 7 8
9 10 11   
inner-loop iteration-4: 
col = 3 
o/p: 
1 2 3 4 
5 6 7 8 
9 10 11 12

"""