my_list=[2,3,4,5,6]
print(type(my_list))

print(my_list[0])

my_list.append(10)
print(my_list)

my_list.remove(2)
print(my_list)

my_list.pop(3)
print(my_list)

del my_list[0]
print(my_list)

fruit_list=["apple","banana","orange", "kiwi"]
my_list.extend(fruit_list)
print(my_list)


# list comprehension
new_list=[]

for x in fruit_list:
    if "a" in x:
        new_list.append(x)
print(new_list)

new_list=[x for x in fruit_list if "b" in x]
print(new_list)

ranging_list=[ x for x in range(11)]
print(ranging_list)

#slicing
print(ranging_list[3:])

