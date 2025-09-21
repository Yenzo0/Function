#Name: Hugo Pires Almeida
#Assignment: Functions :D

# 1. Area of a circle
def area(radius):
    return 3.1416 * radius**2

# 2. Total due with tax
def total_due(money, tax):
    return money + money * tax/100

# 3. Fahrenheit conv to Celsius
def to_celsius(f):
    return (f - 32) * 5/9

#Area of a Circle input/output
r = float(input("Radius: "))
print(round(area(r), 2))

#Taxes input/output
money = float(input("Money: "))
tax = float(input("Tax %: "))
print(round(total_due(money, tax), 2))

#Temp input/output
f = float(input("Fahrenheit: "))
print(round(to_celsius(f), 5))







