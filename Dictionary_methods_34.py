ep1 = {1 : 45, 123 : 89, 567 : 99}
ep2 = {22 : 44, 12 : 90}
print(ep1)
print()
print(ep2)
print()
print(ep1.update(ep2))
print()
print(ep1)

# to  remove a pair we use pop(key) method
ep1.pop(567)
print()
print(ep1)
# /to remove last item
ep1.popitem()
print()
print(ep1)