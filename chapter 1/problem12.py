'''What  are various data type available in python expalain with example.
ans. Python provides a several type of data type that are used to store values. These data type catogrise into various categories such as numeric, string , list , dictionaries etc. 
1. Numeric data type : These data type are used to store numeric values.
a) int: Represent integer value.(positive & negative number).'''
x = 10 
y = 5
print(type(x))

# b) float: represent decimal value.
z = 16.23
w = 55.33
print(type(z))


# c) complex: Represent complex number.(Numbers with real and imaginary parts)
a = 3+7j
b = 5+9j
print(type(a))

# 2. sequence data type.
# a) str: represent a sequence of character.(string)
message = "Hello, world!"
print(type(message))

# b) list: Represent collections of ordered items that are mutable(can be changed)
fruits = ["apple","banana","cherry"]
print(type(fruits))

# c) tuple: Represent collections of ordered item that are immutable(can't be changed)
coordinates = (1,2,3)
print(type(coordinates))

# d) range: represent an immutable sequence of numbers used for looping a specific number of items.
number = range(5)
print(type(number))

# 3. Text Type 
# a) str: represent a sequence of characters.
name = "jhon"
print(type(name))

# 4. Mapping type
# a) dict: Represent an un ordered pair of key-values.
student = {'name','aman','age',22,'major','computer science'}
print(type(student))

# 5.set type
# a) set: represents an unordered collection of unique item.
fruits_set = {'apple','mango','banana'}
print(type(fruits_set))

# b) frozenset: represent an unordered collection of unique item that is immutable.
frozen_fruits = frozenset(['apple','banana','cherry'])
print(type(frozen_fruits))

# 6. boolean data type:
# a) bool: Represent a logical value.(True or false)
is_adult = True
is_young = False
print(type(is_adult))

# 7. Binary data type
# a) bytes: represent an immutable sequence of bytes.(binary data)
byte_data = b'Hello, world!'
print(type(byte_data))

# b) bytearray: represent a mutable sequence of bytes.(binary data)
byte_array = bytearray([65,66,67])
print(type(byte_array))

# c) memmory view: represent mutable view of buffer .
data = bytearray([1,2,3,4,5])
view = memoryview(data)
print(type(view))

# 8.None data type 
# a) none: Represents the absence of a value.
var = None
print(type(var))

