# Exception handling i Python



print("Let's print a table\n")
a = input("Enter a Number:  ")
print()

try:
   for i in range(1,11):
     print(f"{int(a)}*{i} = {int(a) * i}")

except:
   print("Invalid input\n") 
   print("Example of Exception Handling\n")    


print("Some important code\n")


#  There are different types of error in python.

try:
   a = int(input("Enter a number:  "))
   print()
   num = [1,5,6,7,8,9]
   print(num[a])
except ValueError:
   print("Entered Value is Not an Integer.\n")
except IndexError:
   print("Index is Out of bound. IndexError")   
