expense_list = []
num_item = int(input("Enter total number of Expense: "))
for i in range(num_item):
    Name = input("Enter Name of Expense: ")
    Price = int(input("Enter Price: "))
    Category = input("Enter Category: ")
    expense_dict = {
        "name" : Name,
        "price" : Price,
        "category" : Category
    }
    expense_list.append(expense_dict)
print(" Displaying Items ")    
for item in expense_list:
    print("Expense Name: ",item["name"])
    print("Price: ",item["price"])
    print("Category: ",item["category"],"\n")  
print("Displaying Total Expenses")      
total_expense = 0    
for item in expense_list:
    total_expense += item["price"]    
print("Total Expense: ",total_expense) 
print(" Displaying Highest Amount ")   
high_expense = 0
high_expense_name = ""
for item in expense_list:
    if(item["price"] > high_expense):
        high_expense = item["price"]
        high_expense_name = item["name"]
print("Highest Expense: ",high_expense_name)
print("Highest Amount: ",high_expense) 
print(" Diaplaying Average Amount ")
average_expense = 0
for item in expense_list:
    average_expense = total_expense/len(expense_list)
print("Average Expense: ",average_expense)  
search_category = input("Enter Category to Search: ")
found = False
for item in expense_list:
    if(item["category"] == search_category):
        print(item["category"]," - ",item["price"])
        found = True
if not found:
    print("Category Not Found")    
expense_set = set()
for item in expense_list:
    expense_set.add(item["category"])
print("Unique Categories: ")
for item in expense_set:
    print(item) 
with open("expense.txt","w") as f:
   expense_list1 = []
   for item in expense_list:
    expense_list1.append(item)
   expense_str = str(expense_list1) 
   f.write(expense_str)
with open("expense.txt","r") as f:
    data = f.read()
    print(data)
with open("expense.txt","r") as f:
    search_name = input("Enter expense name to search: ") 
    found = False
    for item in expense_list1:
        if(item["name"] == search_name):
            print("Name: ",item["name"])
            print("Price: ",item["price"])
            print("Category: ",item["category"])
            found = True
    if not found:
        print("Not FOUND!")









