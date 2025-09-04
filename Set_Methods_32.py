# Union of Set (Merging of Set)
s1 = {6,1,3,4,5,2}
s2 = {2,3,7,8,9,10}

print("Here we are going to join two sets")
print()
print(s1.union(s2))
print()
print(s1)
print()
print(s2)
print()
# Updating Set 1 with Set 2
s1.update(s2)
print(s1)
print()

# Intersection
print("Intersection Here:")
print()
s3 = {2,3,4,5,6,7}
s4 = {4,55,6,7,89,12}
print(s3.intersection(s4))
print("Symmetric Difference")
s5 = s3.symmetric_difference(s4)
print()
print(s5)
print()
print(s3.isdisjoint(s4))

# To update single Item in set use add() method
s3.add("Praveen")
print(s3)

# To remove an item from set use remove() or discard() method
# the difference between remove() and discard() is that 
# remove() method generate error while discard() does not.

s3.remove("Praveen")
print()
print(s3)
print()

s3.discard("Praveen")
print(s3)
print()

# To remove a item in a set we use pop() method

print(s3.pop())
print()
print(s3)
print()

# del keyword just deletes an entire set.
del s3
# print(s3)

# To clear the entire set without deleting it use clear() method.

print(s2)
print()
s2.clear()
print(s2)


# To find an Item in Set
if 3 in s4:
    print("YEs")
else:
    print("No")

