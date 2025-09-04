# It is another immutable data type in Python, 
# It is a combination of key-value pair.

dictt = {
    1 : "Praveen",
    2 : "Akash",
    3 : "Kishan"
}

# print(type(dictt))
# print()
# print(dictt)
# print()
# print(dictt[2])
# # print(dict.get(2)) It does not throw error if key is not There.
# print()
# print(dictt.keys())
# print()
# print(dictt.values())
# print()
# for key in dictt.keys():
#     print(f"For corresponding number {key}, the name is {dictt[key]}")
# print()

print(dictt.items())
print()

for key, value in dictt.items():
    print(f"The corresponding key is {key} and value is {value}")
