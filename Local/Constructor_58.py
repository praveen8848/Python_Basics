# Constructor is a special method in a class used to create and initialize an object of a class.
# There are different types of constructors.
# Constructors is invoked automatically when an object of a class created.

class Person:
    def __init__(self,n,o,a):
        print("Hey I am using constructor.")
        self.name = n
        self.occupation = o
        self.age  = a
    

    def info(self):
        print(f"{self.name} is a {self.occupation} and he is {self.age} year old.")


a = Person("Praveen", "Student", 19)
a.info()


a.name = "Akash"
a.occupation = "SDE"
a.info()
# To pass the above information name = "Akash" and occupation = "SDE" we use constructor.
 

 