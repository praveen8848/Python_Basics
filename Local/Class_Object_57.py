# We are going to construct a class.

# Creating class
class person:
    name = "Akash"
    department = "CSE"
    number = 234

    # Creating Method

    # The self parameter is a reference to the current instance of the class,
    # and is used to access variables that belongs to the class.
    def info(self):
        print(f"{self.name} is a {a.department} student.")

#Syntax for creating Object
a = person()
print(a.name)

a.info()

# Changing the name:
a.name = "Pankaj"
a.department = "ECE"
#print(a.name, a.department)
a.info()


b = person()
b.name = "Kishan"
b.department = "EE"
b.info()