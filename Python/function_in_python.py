#strings are immutable (unchangeable)

a="Harry!!!!!!!"
print(len(a))   #length of string
print(a.upper()) #conversion to uppercase
print(a.lower())  #conversion to lowercase
print(a.rstrip("!"))  #removes the trailing characters only not the leading characters
print(a.replace("Harry","Jhon")) #replace all the harry words
print(a.split("!"))  #splits the string from the given character and returns a list of substrings


#capitalize() function turns only the first character of the string to uppercase and the rest other characters of the string are tured to lowercase.
str1="introduction To string Methods"
str2=str1.capitalize()
print(str2)


#center() function aligns the string to the center as per the parameters given by the user.
str3="Welcome to the console!!!"
print(str3.center(50))

#count() 
print(str3.count("Welcome"))


#endswith() ,startswith() method checks if the string ends with a given value. If yes return True else return False.
print(str3.endswith("!!!!"))

#find() and index()
str="he's name is Dan.He is a good boy"
print(str.find("ishh"))
#print(str.index("ishh"))

#isalnum() checks if the string is alphanumeric or not.
strr="Hello123"
print(strr.isalnum())

#isalpha(), islower(),isupper()
print(strr.isalpha())

#isprintable()
str4="Hello\nWorld"
print(str4.isprintable())

#swapcase()

#title()
str="His name is dan. dan is a good boy"
print(str.title())
print(str.swapcase())
