'''To find the length of string we use len() function
'''

fruit='banana'
fruitlen=len(fruit)
print('The length of banana is:',fruitlen)

print(fruit[1:4])  #slicing the string fron index a to 3.
print(fruit[0:4]) #includeing 0 but not 4

print(fruit[2:-2]) 
print(fruit[-3:len(fruit)-1])
print(fruit[0:len(fruit):2]) #slicing the string from 0 to length of string with step 2
print(fruit[0:len(fruit):3]) #slicing the string from 0 to length of string with step 3