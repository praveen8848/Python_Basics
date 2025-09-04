


'''f = open('akash.py','r')
while True:
    line = f.readline()
    if not line:
        print(line, type(line))
        break
    print(line)'''

f = open("MyFile2.txt", 'w')
lines = ['Apple\n', 'Boy\n', 'Cat\n', 'Dog\n']

f.writelines(lines)
f.close()
