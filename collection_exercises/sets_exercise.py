
# sets are unchangable and unordered

set1={1,2,3,4,5}
print(type(set1))
print(len(set1))

# if we want to add a new item

set1.add(6)
print(set1)

fruit_set={"banana", "apple", "orange"}

set1.update(fruit_set)
print(set1)

#remove

set1.remove(5)
print(set1)

# discard, does not raise error if item does not exists

#pop, remove a random item

set1.pop()
print(set1)

# clear 
set1.clear()
print(set1)