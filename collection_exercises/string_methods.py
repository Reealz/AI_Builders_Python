text = "Sunny day"
print(text.upper())
print(text.lower())


# text.title(), Sunny Day
# swapcase() lower to upper and upper to ...
# text.strip(), takes the spaces from sides 
# text.lstrip(), space from left and rstrip(), space from right 
# text.replace("Sunny", "funny")
# replace can be used in many ways!!
# text.find("Sunny")
# we get the index 

print(text.index("Sunny"))

fruit = "banana"
print(fruit.count("a"))
print(fruit.count("n"))

# text.split(), we split the sentence into words in a list
# .join(words), join some words to the list

value = "Hello"
print(value.isalpha()) # only letters, True 
print(value.isdigit()) # False 
print(value.isalnum())
# value.endswith(".pdf")
# print("Sara" in sent), or we can use not in sent 

# escape characters 
print("hello\nworld")

# fruit[0] = "B", error
# we can use slicing 
fruit = "B" + fruit[1:]
print(fruit)