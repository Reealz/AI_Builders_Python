age ="22"
print(age)
print(type(age))

age = int(age)
print(type(age))

price ="50"
quantity = 3

total =int(price) * quantity
print(total)

# types of casting 

# Implicit
number = 5+5.5
print(type(number))


# Explicit
number=float(5)
print(type(number))

x="10"
y=5

result =int(x) + y
print(result)

value = str(10)
print(type(value))

print(int(number))
print(int(9.9))
print(int(-5.9))

print(int(True))  # from boolean to integer
print(int(False))

print(bool(0))
print(bool(1))
print(bool(10))
print(bool(0.01))

print(bool(""))
print(bool("hello"))

# depends on if the string is empty or not

n= "24"
n= int(n)
print(type(n))

#sentence = int("Hello")
#print(sentence)
#print(type(sentence))

#decimal= int("10.5")
#print(decimal)
#print(type(decimal))

decimal= "10.5"
decimal= float(decimal)
decimal= int(decimal)
print(decimal)
print(type(decimal))

decimal=int(float("10.5"))
print(decimal)

