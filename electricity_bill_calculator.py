num = int(input("Enter number of electricity consumed:"))
if(num <= 100):
    s = num * 2
elif(num > 100 and num <= 200):
    s = (100*2)+((num-100)*3)
else:
    s = (100*2)+(100*3)+((num-200)*5)
print("Total Bill =",s) 
