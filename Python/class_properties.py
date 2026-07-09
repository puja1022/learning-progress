'''Class Properties 
Properties are variables that belong to a class. They store data for each object created from the class.
'''

'''Access Object Properties
You can access the properties of an object by using the dot notation:'''

'''Modify Object Properties
You can modify properties on objects like this:'''

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Tobias", 25)
print(p1.age)

p1.age = 26
print(p1.age)


# We can also delete the properties of an object by using the del keyword:

