# In python Lambda function is a small anonymous function without a name. It is defined using Lambda Keyword.

def func(x):
    return x*x

print(func(5))

# Here func() is a function.
func = lambda x : x*x
print(func(6))

# Here avg is function.
avg = lambda x,y ,z: (x+y+z)/3

print(avg(2,3,5))


