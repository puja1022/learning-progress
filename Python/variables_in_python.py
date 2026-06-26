'''This is about the variables and data types in python
We can know the type of  variable by using the type() function.


Some built-in data types are:1. Numeric types: int,float,complex
2. Sequence types: List,tuple,range
   Where list is the collection of different data elements.
   And tuple is similar to list but it is immutable.
   
3. Text type: str

4.Mapped data: dict
  This is the collection of key_value pairs.
'''

a=complex(10,22)
b=True
c="Harry"
d=None
print('The type of a is:',type(a))
print('The type of a is:',type(b))
print('The type of a is:',type(c))
print('The type of a is:',type(d))

list1=[1,2.3,[4,5],["apple","banana"]]
print(list1)

tuple1=(("parrot","sparrow"),("Lion","Tiger"))
print(tuple1)

dict1={"name":"Harry","age":24,"city":"New York"
}
print(dict1)