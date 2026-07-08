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

'''Multiple Parameters
The __init__() method can have as many parameters as you need:'''

class Employee:
  def __init__(self, name, age, city, country):
    self.name = name
    self.age = age
    self.city = city
    self.country = country

p1 = Employee("Linus", 30, "Oslo", "Norway")

print(f'Name: {p1.name}')
print(f'Age: {p1.age}')
print(f'City: {p1.city}')
print(f'Country: {p1.country}')


'''Self Parameter
The self parameter is a reference to the current instance of the class, 
and is used to access variables that belong to the class. 
'''

class Student:
    def __init__(self, name = "Liaana", age = 23):
        self.name = name
        self.age = age
        
    def greet(self):
        print(f'Hello, my name is {self.name} and I am {self.age} years old.')
        
S1 = Student("Aanya", 20)
S2 = Student()

S1.greet() # Output: Hello, my name is Aanya and I am 20 years old.
S2.greet() # Output: Hello, my name is Liaana and I am 23 years old.




