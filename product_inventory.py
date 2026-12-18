products = [{
    "name":"Laptop",
    "price":50000,
    "quantity":2},
    {
        "name":"Mouse",
        "price":500,
        "quantity":5
    },
    {
        "name":"keyboard",
        "price":1000,
        "quantity":3
    }]
def product_inventory(products):
    for product in products:
        print(product["name"])   
    for total in products:
        total_value = total["price"] * total["quantity"]
        print("Total Value of Each Product = ",total_value)
    total_product_values = 0  
    for totals in products:
        total_value = totals["price"] * totals["quantity"]
        total_product_values += total_value    
    print("Total Product Values = ",total_product_values)
    high_value = 0 
    high_product = ""
    for high in products:
        total_value = high["price"] * high["quantity"]
        if(total_value > high_value):
            high_value = total_value
            high_product = high["name"]    
    print("Highest value among Products is: ",high_product,":",high_value)  
    low_value = float("inf")
    low_product = ""
    for low in products:
        total_value = low["price"] * low["quantity"]
        if(total_value < low_value):
            low_value = total_value
            low_product = low["name"]    
    print("Lowest value among all product is: ",low_product,":",low_value)                
product_inventory(products)


