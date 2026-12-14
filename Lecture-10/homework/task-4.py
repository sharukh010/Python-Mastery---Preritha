target = int(input())
daily_pages = []
days = 0 
while True: 
    pages = int(input())
    daily_pages.append(pages)
    days += 1
    if sum(daily_pages) >= target: 
        print(f"Goal reached in {days} days..")
        break 

print(f"Pages: {daily_pages}")
print(f"Biggest day: {max(daily_pages)}")