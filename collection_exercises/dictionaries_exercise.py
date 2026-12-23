my_dict={

    "name":"Reem",
    "age": 23,
    "colors": ["yellow","green", "red"]
}

print(my_dict)
print(type(my_dict))
print(len(my_dict))

my_dict2={

    "name":"Reem",
    "age": 23,
    "colors": ["yellow","green", "red"]
}
print(my_dict2)

my_dict2["name"]= "luna"
print(my_dict2)

# we can use update to update the dictionary

del my_dict["name"]
print(my_dict)