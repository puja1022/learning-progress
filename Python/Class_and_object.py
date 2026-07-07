'''Python Classes/Objects
Python is an object oriented programming language.
Almost everything in Python is an object, with its properties and methods.
A Class is like an object constructor, or a "blueprint" for creating objects.
'''

'''Create a class 
To create a class, use the keyword class:'''

class Myclass:
    x = 5
    y = 10
    
'''Create Object
Now we can use the class named Myclass to create objects:'''

#Create an object named p1, and print the value of x:

p1 = Myclass()
print(p1.x)

'''Creating the multiple objects of the same class'''
#Create multiple objects from the Myclass class, and print the value of x for each object:

obj1 = Myclass()
obj2 = Myclass()
obj3 = Myclass()

print(f"The value of x is accessed from obj1:  {obj1.x}")
print(f"The value of y is accessed from obj2: {obj2.y}")
print(f"The sum of values of x and y is accessed from obj3: {obj3.x +obj3.y}")


'''Delete Object
You can delete objects by using the del keyword:'''

#Such as deleting the object named p1:
del p1

print(p1.x) #This will raise an error because p1 is deleted and no longer exists.


'''The Pass Statement
Since class definitions cannot be empty, but for some reason if you have a class definition with no 
content, put in the pass statement to avoid getting an error.'''

class Emptyclass:
    pass 
#now if we try to run the code, it will not raise an error 

