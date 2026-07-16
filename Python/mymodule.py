'''Python Modules
A module is a file containing a set of functions you want to include in your application.
To create a module just save the code you want in a file with the .py extension.
'''

def greeting(user):
    print("Hello,", user ,"Welcome to the python module!")
    print("\nWant to learn more about python modules? Visit: https://www.w3schools.com/python/python_modules.asp")
    
Person = {"name": "Aanya",
          "age": 20,
          "gender": "female",
          "Degree": "PHD in Computer Science"
         }

def show():
    print("Name:", Person["name"])
    print("Age:", Person["age"])
    print("Gender:", Person["gender"])  
    print("Degree:", Person["Degree"])
    
    