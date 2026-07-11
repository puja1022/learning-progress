'''Built-in Math Functions
The min() and max() functions can be used to find the lowest or highest value in an iterable:'''

# Example
x = min(1, 2, 3, 4, 5)
y = max(1, 2, 3, 4, 5)
print(x) # Output : 1
print(y) # Output : 5


#The abs() function returns the absolute (positive) value of the specified number:

z = abs(-7.25)
print(z)# Output : 7.25
print(abs(7.25)) # Output : 7.25

#The pow() function returns the value of x to the power of y (xy):

w = pow(2, 3)
print(w) # Output : 8

'''The round() function rounds a numbers to the nearest integer, or to the specified number of decimals:'''

a = round(5.76543, 2)
print(a) # Output : 5.77

'''The Math Module
Python has also a built-in module called math, which extends the list of mathematical functions.

To use it, you must import the math module:

When you have imported the math module, you can start using methods and constants of the module.
The math.sqrt() method for example, returns the square root of a number:

'''
import math
x = math.sqrt(64)
print(x)

'''The math.ceil() method rounds a number upwards to its nearest integer, 
and the math.floor() method rounds a number downwards to its nearest integer, and returns the result:'''


x = math.ceil(1.4)
y = math.floor(1.4)
print(x) # Output : 2
print(y) # Output : 1

#The math.pi constant, returns the value of PI (3.14...):

print(math.pi)

