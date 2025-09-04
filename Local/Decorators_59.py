# Python Decorators are very powerful anf very versatile tool that allow you to
# modify the behaviour of the function anf methods. They arwe a way to extend the 
#  functionality of a function or method without modifying its source code.


def greet(fx):
    def modified(*args, **kwargs):
        print("Good Morning")
        fx(*args, **kwargs)
        print("Usecase of Decorators.")
    return modified    

@greet
def hello():
    print("How are you?")

@greet
def addition(a,b):
    print(f"The sum of {a} and {b} is : ",a+b)
    return

hello()
print()
addition(1,2)
