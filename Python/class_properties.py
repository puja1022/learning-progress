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

'''Class Properties vs Instance/Object Properties
Properties defined inside __init__() belong to each object (instance properties).
Properties defined outside methods belong to the class itself (class properties) 
and are shared by all objects:
'''
class Human:
  species = "Human" # Class property

  def __init__(self, name):
    self.name = name # Instance property

p1 = Human("Emil")
p2 = Human("Tobias")

print(p1.name)
print(p2.name)
print(p1.species)
print(p2.species)


'''Modifying Class Properties
When you modify a class property, it affects all objects:
'''
class Person:
  lastname = ""

  def __init__(self, name):
    self.name = name

p1 = Person("Linus")
p2 = Person("Emil")

Person.lastname = "Refsnes"

print(p1.lastname)
print(p2.lastname)

'''Add New Properties
You can add new properties to existing objects:'''

p1.age = 25
p1.nationality = "Norwegian"
print(p1.nationality)
print(p1.age)

