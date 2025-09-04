# Getter in Python are method that are used to access the valuesof a object's properties.
# They are used to return the value of a specific property and are typically defined using the @property decorator.

class Myclass:
    def __init__(self, value):
        self._value  = value
    
    def show(self):
        print(f"Value is {self._value}")

# Getter
    @property
    def ten_value(self):
        return 10*self._value
    

    @ten_value.setter
    def ten_value(self, new_value):
        self._value = new_value/10
        return 10*self._value


obj = Myclass(10)
obj.ten_value = 67
print(obj.ten_value)
obj.show()