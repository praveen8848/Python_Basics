import pandas
print("Hii")

def reverse_String(s):
    word = s.split()
    reversed_word = word[: : -1]
    # oin(reversed_word)
    return reversed_word    


s = "My name is Praveen Verma"
rev = reverse_String(s)
ssd = ' '.join(rev)
print(ssd)
print()
print(s[: : -1])