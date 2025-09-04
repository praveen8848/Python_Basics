# Set Data Structure act Like HashSet in Java
# Deals with Data Duplicacy
# Set is Immutable Data Type.
# It do not contain duplicate data type.
# It does not maintain order of data.

sets = {2,4,5,6,7,2,4}
print(type(set))
print()
print(set)
print()
s = {"Praveen", 3,6,3,7,38,9,2,"Abhishek", False, True}
print(type(s))
print()
print(s)

# To create empty set there is special syntax
emptyset = set()
print(type(emptyset))


#  Accessing
for value in sets:
    if(value%2 == 0):
        print("AAA")
    else:
        print("BBBB")    