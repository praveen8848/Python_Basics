# List in Python
# List in Python is mutable.
# It can have multiple datatypes.

# list = [2,4,5,7,8]
# print(list)
# print(type(list))

# print(list[0])
# print(list[2])

# ll = [2,5,"Praveen", 0];
# print(ll)
# print(type(ll))
# # Negative Indexing is possible in Python.
# print(ll[-3])

# marks = [2,5,3,7,9,5, "Praveen"]

# if 7 in marks:
#     print("yes")

# if "een" in "Praveen":
#     print("Yes")

# print(marks[1:-1])  

# print(marks[1:5:2])

# List Comprehension are used to create new List form other iteerables like lists, tuples,
# dictionaries, sets and even in arrays and Srings.

lst = [i+2 for i in range(4)]
print(lst)
print()

lst = [i+2 for i in range(10) if i%2 == 0]
print(lst)