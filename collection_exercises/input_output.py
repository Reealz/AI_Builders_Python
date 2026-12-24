# f string 

name = "Sara"
age = 25 

print(f"Name is {name} and her age is {age}")

name = input("Enter your name:")
print(f"Hello {name}")
print(type(name))

age = int(input("What is your age :"))
print(f"Her age is {age} old")
print(type(age))

price = float(input("Enter the price of the product:"))
quantity = int(input("Enter the quantity"))

total = price * quantity
print(total:.2f) # two decimal !!