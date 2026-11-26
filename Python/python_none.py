'''None is a special constant in python that represents the absence of a value or a null value.
It is an object of its own datatype, the NoneType. 
None is not the same as 0, False, or an empty string. It is a data type of its own (NoneType) and only None can be None.'''

x=None
print(x)

'''use type() to check the data type of None'''
print(type(x))

#comparing the none value with other values
result=None
if result is None:
    print("result is NOne")
 
else:
    print("result is not None")
    
'''None can be used as a default value for function arguments.'''
def my_function(arg1, arg2=None):
    if arg2 is None:
        arg2 = []
    arg2.append(arg1)
    return arg2



    