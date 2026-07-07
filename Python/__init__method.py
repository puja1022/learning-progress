'''The __init__() Method
All classes have a built-in method called __init__(), which is always executed when the class is being initiated.
The __init__() method is used to assign values to object properties, or to 
perform operations that are necessary when the object is being created.

'''
#Create a class named Person, use the __init__() method to assign values for name and age:

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
 
person1 = Person("Aanya", 20)
print(f"Name: {person1.name}\n Age: {person1.age}")    


'''Default Values in __init__()
You can also set default values for parameters in the __init__() method:'''

class Person:
    def __init__(self, name, age=21):
        self.name = name
        self.age = age

person2 = Person("Bobby")
print(f"Name: {person2.name}\n Age: {person2.age}")