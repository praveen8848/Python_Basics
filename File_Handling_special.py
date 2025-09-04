# seek() and tell()

# seek() function allows you to move the current position within a file to a specified point.

with open('MyFile2.txt','r') as f:
    data = f.read()
    print(data)
    print()

    f.seek(10)
    print(f.tell())
    print(f.read(5))

with open('file.txt','w') as f:
    f.write("Hello world!")
    f.truncate(5)


with open('file.txt','r') as f:
    print(f.read())    
