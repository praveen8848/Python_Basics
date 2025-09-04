# is compares the exact location of two objects in the memory
# whereas '==' compares the values of two objects.


a = 4
b =  4
print(a is b) # True
print(a == b) # True

a = [1,2,3,4]
b = [1,2,3,4]
print()
print(a is b) # False
print()
print(a == b) # True

c = "Harry"
d = "Harry"
print()
print(c is d)
print(c == d)
# Immutable datatypes are returned true by both operators.