# The Enumerate function is a built in function that allows you to loop
# over a sequence (such as a list, tuple or String) and get the index
# and value of each element in the sequence at the same time. 

# marks = [12,34,66,77]
# index = 0
# for mark in marks:
#     print(mark)
#     if(index == 3):
#         print("Okay")
#     index += 1    

# Use of enumerate
marks = [12,34,66,77]
for index, mark in enumerate(marks):
    # index has index of list
    # mark has value of that index
    # this act as unpacked tuple
    print(mark)
    if(index == 3):
        print("Okay")
    index += 1    

print("From Here ")
for i, mark in enumerate(marks, start= 3):
        print(mark)
        print(i)
        if(i == 5):
             print("Hii")
             print(i,mark)