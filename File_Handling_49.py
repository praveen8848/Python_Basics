# Before we perform any operation on the file we must open it.
# In python there is open() function that takes two argument first one is 
# file name and second one is the mode in which you want to open the file. 


# Opening the file
"""
f  = open('Myfile.txt', 'r')

text = f.read()
print(text)

# closing file
f.close()
"""

# Read mode (r) : This mode opens the file for readinng only.
#                 It is also default mode.

# Write Mode(w) : This mode opens the file for writing only and creates new file when it does not exist.
# append mode(a) : This mode opens the file for appending only.It also creates new file when it does not exist.
# create Mode(x) : This mode create a file and gives an error if it exist.
# text (t): used for reading with 'r'
# binary (rb) : To read binary files.


# WRITING MODE
# It will overwite the content already present in the file.
"""""
f = open('Myfile.txt', 'w')

f.write("Thats good!")
f.close()
"""""

# APPENDING A FILE
'''''f = open('Myfile.txt', 'a')
f.write(" what else !")
f.close()'''''

# Using With keyword which do not need to close 

with open('akash.py', 'r') as f:
    
    print(f.read())
     

    

f = open("Myfile.txt", 'r')
text = f.read()
print(text)    



