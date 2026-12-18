def fahrenheit(f):
    c = 5*(f-32)/9
    return c
f = int(input("Enter temperature in fahrenheit:"))
print("Converted celsius to fahrenheit = ",fahrenheit(f))