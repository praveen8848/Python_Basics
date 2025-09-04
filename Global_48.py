# We will se Local and Global variable.
# If a variable is defined in a method or scope then the variable is called local Variable.
# It can only be used inside that method and scope.
# Where as Global variables are defined outside the method or function and can be used anywhere in that program or file.
   

# Global Variable
x = 5
print(x)
print() 


def example():
    # Local Variable
    # to make x global variable, we use a keyword called Global.
    global x
    x = 10
    print(x)

example()
# calling Local Variable
print(x)