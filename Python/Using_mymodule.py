'''Here we are importing the module named 'mymodule' and going to use the function 
'greeting()' defined in the module we created in the file 'mymodule.py' '''
import mymodule
mymodule.greeting("Aanya")

print("\n")
mymodule.show()

#importing from a module

from mymodule import Person
print("\n")
print("Today's talented student is Ms.", Person["name"])
#
#
#
#
#
#
#