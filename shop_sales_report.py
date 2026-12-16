num = int(input("Enter total items of sales:"))
lis = []
for i in range(num):
    item = int(input(f"Enter Price{i+1}:"))
    lis.append(item)
print("All Prices: ",lis)
total_sales = sum(lis)
print("Total Sales: ",total_sales)
print("Highest Price: ",max(lis))
print("Lowest Price: ",min(lis))
count = 0
for j in lis:
    if(j >= 500):
        count += 1
    else:
        pass
print("Item above 500: ",count)
unique_prices = set()                
for i in lis:
    unique_prices.add(i)
print("Unique Prices: ",unique_prices)