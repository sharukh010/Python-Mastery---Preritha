nums = [1,2,3,4,5]

# print(nums.index(5)) # the first occurence of the value
# print(nums.index(10))

# membership operator (in)

# print(10 in nums)

# print(nums.copy())
# alex = ["pizza","burger","fries"]
# # bob = alex 
# bob = alex.copy()
# alex[0] = "KFC"
# print(alex)
# print(bob)

# print(nums.count(1)) # gives the count of value in the list 

# nums.extend([6,7,8,9,10]) # extends the original list
# print(nums)

# nums.insert(1,10) # inserts the element at given position 
# print(nums)
# print(nums.pop())
# print(nums.pop(0)) 
# nums.sort() # ascending order 
# nums.sort(reverse=True)
# print(nums)
# nums.remove(5) # remvoes the element from the list 
# pop -> takes index , returns the value 
# remove takes value , and returns nothing 
# print(nums)
# nums.clear()
# del nums
# del nums[4] # deleting memory it can't be accessed after deleting 
nums.reverse()
print(nums)