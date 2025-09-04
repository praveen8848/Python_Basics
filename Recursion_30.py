# Calling function from inside function.

def facto(num):
    if(num == 0 | num == 1):
        return  1
    ans = num*facto(num-1)
    return ans

# print(facto(5))    

def fiboo(num):
    if(num == 0):
        return 0
    elif(num == 1):
        return 1
    
    return fiboo(num-1) + fiboo(num-2)


print(fiboo(4))