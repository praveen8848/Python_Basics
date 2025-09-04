# Match case, Switch case
x = int(input("Enter a number below 10: "))

match x:
    case 0:
        print("Match case 1")
    case 2:
        print("This is even number")    
    case _ if(x%3 == 0):
        print(x, "This number is divisible by 3") 
    case _:
        print(x)       