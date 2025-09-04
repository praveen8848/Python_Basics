# # If- else statement

# print("If-else Statement in Python")

# for i in range(20):
#     if(i%2 == 0):
#         print(i, "This is even number")1
#         if(i%2 == 0 and i%3 == 0):
#             print(i, "This number is also divisible by 6")
#         elif(i%4 ==0):
#             print(i, "This number is also divisible by 8")        
#     else:
#         print(i, "This is odd number")

        

# print()
# print("Thank You")


a = int(input("Enter the time in hour "))

if(a>4 and a<10):
    print("Good Morining")
elif(a<4 and a>10):
    print("Good Afternoon") 
elif(a == 12):
    print("Good Night")    