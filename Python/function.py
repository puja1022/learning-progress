'''Python Functions
A function is a block of code which only runs when it is called.
A function can return data as a result.
A function helps avoiding code repetition.

Creating a Function
In Python, a function is defined using the "def" keyword, followed by a function name and parentheses:
'''

def my_function():
    print("Hello, World!")

my_function()

'''Function Names
Function names follow the same rules as variable names in Python:

- A function name must start with a letter or underscore
- A function name can only contain letters, numbers, and underscores
- Function names are case-sensitive (myFunction and myfunction are different)

Example
Valid function names:

calculate_sum()
_private_function()
myFunction2()'''


'''Return Values
To let a function return a value, use the return statement:'''

def get_greeting():
  return "Hello from a function"

message = get_greeting()
print(message)


'''Function Arguments
Information can be passed into functions as arguments. Arguments are specified after the function name, 
inside the parentheses:'''

#Function with single argument
def my_function(fname):
  print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")

'''Parameters vs Arguments
The terms parameter and argument can be used for the same thing: information that are passed into a function.

From a function's perspective:
A parameter is the variable listed inside the parentheses in the function definition.
An argument is the actual value that is sent to the function when it is called.'''

def my_function(name): # name is a parameter
  print("Hello", name)

my_function("Emil") # "Emil" is an argument
my_function("Tobias") # "Tobias" is an argument


'''Multiple Arguments'''
def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Emil", "Refsnes")


'''default parameter value
If we call the function without an argument, it uses the default value:'''
def my_function(name="John"):
    print("Hello", name)

my_function("Emil")
my_function()


'''Arbitrary Arguments, *args
If we do not know how many arguments that will be passed into our function, 
we can add a * before the parameter name in the function definition.
This way the function will receive a tuple of arguments, and can access the items accordingly:'''

def my_function(*kids):
  print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")

