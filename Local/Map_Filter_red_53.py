# In python, the map, filter and reduce functions are built in functions that allow you to apply a function to sequence
# of elements and return a new sequence.

def cube(x):
    return x*x*x


print(cube(2))

l = [2,3,4,5,6]
# To get list of cube of all the element in the above list :-
new = []
for item in l:
    new.append(cube(item))


print(new) 

#  Another way :-
# Using map
# syntax:- map(function name, list or data structure)
newl = list(map(cube,l))
print(newl)
print()

# The filter function requires a function that takes exactly one argument, as it applies that function to each element of the iterable
# The filter function is used to filter elements of an iterable based on a boolean condition.
lst = [1,2,3,18,4,5,6,7,8,9,10,12] 
# filter function filter out even number to another list.
newlist= list(filter(lambda x: x%2 == 0, lst))
print(newlist)
print()

# The reduce function in Python is used to apply a function cumulatively to the items of an iterable,
#  reducing the iterable to a single value. It is part of the functools module, so you need to import it before using.

# from functools import reduce
#  result = reduce(function, iterable, initializer=None)
from functools import reduce
lst = [1,2,3,4,5]
result = reduce(lambda x, y: x+y, lst)
print(result)