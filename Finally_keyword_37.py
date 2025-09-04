# Finally keyword is a part of Exception Handling
# The finally block of code is always executed.

def function1():
    try:
        l = [1,3,5,7,8]
        print(l ,"\n")
        i = int(input("Enter the Number: "))
        print()
        print(l[i])
        return 1
    except:
        print("Some error Occured\n")
        return 0    

    finally:
        # Even the function return in the try block but still it is executed.
        print("This is my usecase, no matter what I am always executed.\n")
   


x = function1();
print(x)        