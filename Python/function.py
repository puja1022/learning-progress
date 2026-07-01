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

