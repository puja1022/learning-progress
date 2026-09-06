'''The match statement is used to perform different actions based on different conditions.

The Python Match Statement
Instead of writing many if..else statements, you can use the match statement.

The match statement selects one of many code blocks to be executed.
'''

'''The match statement is similar to a switch statement in other programming languages.

Syntax
match expression:
  case x:
    code block
  case y:
    code block
  case z:
    code block'''
    
day = 4
match day:
  case 1:
    print("Today is Monday")
  case 2:
    print("Today isTuesday")
  case 3:
    print("Today is Wednesday")
  case 4:
    print("Today isThursday")
  case 5:
    print("Today is Friday")
  case 6:
    print("Today is Saturday")
  case 7:
    print("Sunday")
  case _:
    print("Invalid day")


