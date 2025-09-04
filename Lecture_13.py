# String Slicing
name = "Praveen Verma"
# print(len(name))
# Last index is excluded.
# print(name[0:1]) 
# print(name[0:4])
# print(name[:4]) 


#  Negative slicing is also possible.
# It starts from right side of String and starts from -1.

# print(name[-8:])
# print(name[0:-1])
# print(name[-1:4]) No output.


a = "Praveen"
print(len(a))

# print(a.lower())
# print(a.upper())
  
v = "!! !!! Akash !!!!!!! !!!"
# print(v.rstrip("!"))

# print(v.replace("Akash","Pankaj"))

print(v.split(" "))

#  add 20 spaces in the begining
a = "Welcome to HariDwar to witness a spritual Space.."
print(len(a))

print(a.count("HariDwar"))
# First occurance of Index of "to", if not found return -1.
print(a.find("to"))
print(a.find("ish"))