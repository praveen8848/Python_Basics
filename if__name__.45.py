# print("Hello\n")

# import akash


# # It gives two output because there in akash file welcome() is also called.
# akash.welcome()
# # So to deal with that we use if__name__ == keyword

# welcome()
# li1st=[1,2,3,2,1]
# copyli1st=li1st.copy()
# copyli1st.reverse()
# if(li1st==copyli1st):
#     print("pallindrome")


# lst = [1,2,3,4,3,2,1]
# n = len(lst)
# j = 0
# for i in lst:
#     if(i != lst[n-j-1]):
#         print("Not")
#     j += 1    
# if(j == n):
#     print("yes") 
    
# lst = [1,2,3,4,3,2,1]
# ss = lst[: : -1]
# if(ss == lst):
#     print("Yes")

import akash
# When we import a function or method and call it fom that imported code space the original 
# function also gives output means there are two outputs.
# We use if__name__ = "__main__" in the function from where we import.

akash.welcome()