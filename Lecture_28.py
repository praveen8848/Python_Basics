# String Formatting
sentence = "My name is {1} and I am From {0}"
name = "Praveen"
country = "India"

# print(sentence.format( country,  name))
# print()
# print(sentence)



# another way
print(f"My name is {name} and I am From {country}")

# txt = "The Price is {price:.4f}"
# print(txt.format(price = 78.6745))
print()
price = 46.2354357
txt = f"The Price is {price:.4f}"
print(txt)

print(f"My name is {{name}} and I am From {{country}}")
