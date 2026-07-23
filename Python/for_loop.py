'''The for Loop
With the for loop we can execute a set of statements, one for each item in a list, tuple, set etc.'''
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)
  
'''The break Statement
With the break statement we can stop the loop before it has looped through all the items.'''
for x in fruits:
  print(x)
  if x == "banana":
    break

'''The continue Statement
With the continue statement we can stop the current iteration of the loop, and continue with the next'''
for x in fruits:
  if x == "banana":
    continue
  print(x)
  
  
  '''The range() Function
To loop through a set of code a specified number of times, we can use the range()
'''
for x in range(6):
  print(x)
  
'''nested Loops
A nested loop is a loop inside a loop. The "inner loop" will be executed one time for each iteration of the "outer loop"
'''

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)
    print("\n")

##