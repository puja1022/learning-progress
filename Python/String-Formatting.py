'''F-Strings
F-string allows you to format selected parts of a string.

To specify a string as an f-string, simply put an f in front of the string literal, like this:
'''
txt = f"The price is 49 dollars"
print(txt)


'''Placeholders and Modifiers
To format values in an f-string, add placeholders {}, a placeholder can contain variables, 
operations, functions, and modifiers to format the value.

'''
print("\n")
price = 49
txt = f"The price is {price} dollars"
print(txt)

'''You can also use modifiers to format the value in the placeholder.
A placeholder can also include a modifier to format the value.

A modifier is included by adding a colon : followed by a legal formatting type, like .2f which means fixed point number with 2 decimals:

'''
price = 49
str = f"The price is {price:.2f} dollars"
print(str)


'''Perform Operations in F-Strings
You can perform Python operations inside the placeholders.
You can do math operations:'''

price = 59
tax = 0.25
P = f"The price is {price + (price * tax)} dollars"
print(P)

#You can perform if...else statements inside the placeholders:

age = 25
print(f"You are {'an adult' if age>=18 else 'not an adult'}.")

#You can also call functions inside the placeholders:
def get_name():
  return "John"
print(f"Hello, {get_name()}!")
print(f"Hi, {get_name().upper()}!") #This will work because the function is called and its return value is used.

#######
