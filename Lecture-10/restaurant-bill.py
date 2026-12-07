prices = [] # empty list 
n = int(input("Number of items: "))

for i in range(1,n+1): 
    price = int(input(f"Enter item-{i} price: "))
    prices.append(price)

print(f"Total bill: {sum(prices)}")
print(f"Minimum Price: {min(prices)}")
print(f"Maximum Price: {max(prices)}")
print(f"Prices: {prices}")