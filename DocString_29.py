# Python DocString are  the String Literal
#  that appear "right after the definition, method, class, or method".
#  It s function ius similar to Comments.

def square(num):
    '''This Function takes a number and  returns it's square'''
    print(num**2)

square(5) 
print()
print(square.__doc__)

age = 19
name = input("Enter your name: ")
print(f"Hey {name} your age is:", age)