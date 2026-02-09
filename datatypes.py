#Data Types
# int
# float
# bool
# str
# list
# tuple
# set
# dict
# None

# #Classes -> custom data types

# #Specialized Data Types




# print(type(3+2))
# print(type(2-4))
# print(type(2*4))
# print(type(2/4))
# print(2**4)
# print(6//4)
# print(6%4)

# math functions

# round(3.6) // 4
# abs(-20) // 20


# operator precedence
# ()
# **
# * /
# + -


# complex - rarely used
# print(bin(5)) // 0b101
# print(int("0b101", 2)) # 5

# a,b,c = 5,10,15
# print(a) // 5
# print(b) // 10
# print(c) // 15
# print(a,b,c) // 5 10 15


# iq = 100 -> statement
# user_age = iq / 5 -> statement (iq / 5 -> expression)


# augmented assignment operators
# x = 5
# x += 3  # x = x + 3
# x -= 2  # x = x - 2
# x *= 4  # x = x * 4
# x /= 2  # x = x / 2
# x **= 2 # x = x ** 2
# x //= 3 # x = x // 3
# x %= 4  # x = x % 4


########### Strings ###########
# print(type("Hello, World!"))  # str
# print('Hello, World!')  # Using single quotes
# print("Hello, World!")  # Using single quotes

# long_string = '''Hello, 
      

#        World!'''  # Using triple quotes for multi-line strings
# long_string = """Hello, 
      

#        World!"""  # Using triple quotes for multi-line strings

# print(long_string)

# print("""Hello, 
      
#       World!""") # Using triple quotes for multi-line strings

# first_name = "John"
# last_name = "Doe"
# full_name = first_name + " " + last_name
# print(full_name)  # Concatenation

# print("Hello " + 5) # This will raise a TypeError


# type conversion
# str(100)  # '100'
# int("100")  # 100
# float("100.5")  # 100.5
# float(100)  # 100.0
# str(100.5)  # '100.5'
# int(100.5)  # 100
# int("100.5")  # This will raise a ValueError  

# escape_sequences
# name = "Hello, World! \"suraj\""
# print(name)
# \t -> tab space
# \n -> new line
# \\ -> backslash
# \' -> single quote
# \" -> double quote


# formatted strings
# name = "Alice"
# age = 30
# print(f"My name is {name} and I am {age} years old.")  # python 3.6+
# print("My name is {} and I am {} years old.".format(name, age)) # python 2
# print("My name is %s and I am %d years old." % (name, age)) # python 2


# string indexes
# greeting = "Hello, World!"
# print(greeting[0])  # H
# print(greeting[7])  # W
# print(greeting[-1])  # !
# print(greeting[-5])  # o

#[start:stop:step]
# print(greeting[0:5])  # Hello
# print(greeting[7:])  # World!
# print(greeting[:5])  # Hello
# print(greeting[::2])  # Hlo ol!
# print(greeting[::-1])  # !dlroW ,olleH


# immutability
# x = "Hello"
# x[0] = "h"  # This will raise a TypeError
# x = "h" + x[1:]  # This creates a new string and assigns it to x
# print(x)  # hello


# built-in functions and methods
# name = "Alice"
# print(len(name))  # 5
# print(name.upper())  # ALICE
# print(name.lower())  # alice
# print(name.capitalize())  # Alice
# print(name.replace("A", "E"))  # Elice
# print(name.split("i"))  # ['Al', 'ce']

# print("*" * 10)  # **********

############## Booleans ##############

# print(type(True))
# print(False)
# print(bool(0))  # False
# print(bool(1))  # True
# print(bool(""))  # False
# print(bool("Hello"))  # True
# print(bool([]))  # False
# print(bool([1, 2, 3]))  # True
# print(bool(None))  # False

# exercise: calculate age

# birth_year = input("Enter your birth year: ") // 2000
# current_year = 2024
# age = current_year - int(birth_year) // 24 years old
# print(f"You are {age} years old.")


# exercise: password masking
# name = input("What is your name? ")
# password = input("Enter your password")
# password_length = len(password)
# secret = "*" * password_length
# print(f"Hello, {name} Your password is {secret} and it is {password_length} characters long.")



############## List ##############
# LIST === array in php, js, java

# List slicing

# amazon_cart = ["laptop", "phone", "headphones", "mouse", "keyboard"]
# print(amazon_cart[0])  # laptop
# print(amazon_cart[1])  # phone
# print(amazon_cart[-1])  # keyboard
# print(amazon_cart[0:3])  # ['laptop', 'phone', 'headphones']
# print(amazon_cart[2:])  # ['headphones', 'mouse', 'keyboard']
# print(amazon_cart[:3])  # ['laptop', 'phone', 'headphones']
# print(amazon_cart[::2])  # ['laptop', 'headphones', 'keyboard']
# print(amazon_cart[::-1])  # ['keyboard', 'mouse', 'headphones', 'phone', 'laptop']

# amazon_cart[0] = "laptop pro"  # This will change the first item in the list
# print(amazon_cart)  # ['laptop pro', 'phone', 'headphones', 'mouse', 'keyboard']

# amazon_cart[0:3] // gives us a new list with the first 3 items without modifying the original list
# print(amazon_cart[0:3])  # ['laptop pro', 'phone', 'headphones']
# print(amazon_cart)  # ['laptop pro', 'phone', 'headphones', 'mouse', 'keyboard']


# amazon_cart = ["laptop", "phone", "headphones", "mouse", "keyboard"]
# new_cart = amazon_cart
# new_cart[0] = "laptop pro max"
# print(new_cart)  # ['laptop pro max', 'phone', 'headphones', 'mouse', 'keyboard']
# print(amazon_cart)  # ['laptop pro max', 'phone', 'headphones', 'mouse', 'keyboard']
# this is because both new_cart and amazon_cart are referencing the same list in memory. To create a copy of the list, we can use slicing or the list() constructor.


# matrix
# matrix: 2D array usually used in machine learning, graphics, etc.
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(matrix[0][1]) # 2


# List methods
# numbers = [1, 2, 3, 4, 5]
# print(len(numbers))  # 5

# adding items to the list
# numbers = [1, 2, 3, 4, 5]
# new_list = numbers.append(6); # it check the list in-place and returns None
# print(numbers)  # [1, 2, 3, 4, 5, 6]
# print(new_list)  # None

# numbers = [1, 2, 3, 4, 5]
# new_list = numbers.insert(3, 10)  # it check the list in-place and returns None
# print(numbers)  # [1, 2, 3, 10, 4, 5, 6]
# print(new_list)  # None

# numbers = [1, 2, 3, 4, 5]
# new_list = numbers.extend([7, 8, 9])  # it is like merging array. it change the list in-place by merging the argument list and returns None
# print(numbers)  # [1, 2, 3, 10, 4, 5, 6, 7, 8, 9]
# print(new_list)  # None

# removing items from the list
# numbers = [1, 2, 3, 4, 5]
# new_list = numbers.clear()  # it removes all items from the list and returns None
# print(numbers)  # []
# print(new_list)  # None

# numbers = [1, 2, 3, 4, 5]
# numbers.pop() # it removes the last item from the list and returns it
# print(numbers)  # [1, 2, 3, 4, 5]

# numbers = [1, 2, 3, 4, 5]
# numbers.remove(3)  # it removes the first occurrence of the specified value from the list and returns None
# print(numbers)  # [1, 2, 4, 5]

# return values for pop and remove are different. pop returns the removed item while remove returns None. pop is used when we want to remove an item by index and get the removed item, while remove is used when we want to remove an item by value and we don't care about the removed item.


# searching for items in the list
# basket = ["a", "b", "c", "d", "e"]

# print(basket.index("c"))  # 2
# print(basket.index("x"))  # This will raise a ValueError because "x" is not in the list
# print(basket.index("c", 3))  # This will raise a ValueError because "c" is not in the list starting from index 3
# print(basket.index("c", 0, 3))  # 2
# print(basket.index("c", 3, 5))  # This will raise a ValueError because "c" is not in the list between index 3 and 5

# print("c" in basket)  # True
# print("x" in basket)  # False

# print(basket.count("c"))  # 1 # it counts the number of occurrences of the specified value in the list and returns it. if the value is not found in the list, it returns 0.
# print(basket.count("x"))  # 0


# sorting lists
# basket = [5, 2, 9, 1, 5, 6]
# basket.sort()  # it sorts the list in-place and returns None
# print(basket)  # [1, 2, 5, 5, 6, 9]

# basket = [5, 2, 9, 1, 5, 6]
# print(sorted(basket))  # [1, 2, 5, 5, 6, 9] // it returns a new sorted list and does not modify the original list.
# print(basket)  # [5, 2, 9, 1, 5, 6] because sorted() returns a new sorted list and does not modify the original list.

# basket = [5, 2, 9, 1, 5, 6]
# print(basket.copy())  # [5, 2, 9, 1, 5, 6] // it returns a shallow copy of the list and does not modify the original list.
# print(basket)  # [5, 2, 9, 1, 5, 6] because copy() returns a new list and does not modify the original list

# basket = [5, 2, 9, 1, 5, 6]
# basket.reverse()  # it reverses the list in-place and returns None
# print(basket)  # [6, 5, 1, 9, 2, 5]


#  tricks

# basket = [5, 2, 9, 1, 5, 6]
# print(basket[:]) # [5, 2, 9, 1, 5, 6] // it returns a new list that is a copy of the original list. it is like using the copy() method but it is more concise.

# print(list(range(1, 10)))  # [1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(list(range(10)))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(list(range(1, 10, 2)))  # [1, 3, 5, 7, 9]
# print(list(range(10, 0, -1)))  # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

# new_sentence = " ".join(["Hello", "World", "!"])
# print(new_sentence)  # Hello World !

# list unpacking - like destructuring in js
# a, b, c = [1, 2, 3]
# print(a)  # 1
# print(b)  # 2
# print(c)  # 3 

# a,b,c, *other = [1, 2, 3, 4, 5, 6]
# print(a)  # 1
# print(b)  # 2
# print(c)  # 3
# print(other)  # [4, 5, 6] // it will unpack the remaining items in the list and assign them to the variable other as a list. if there are no remaining items in the list, it will assign an empty list to the variable other. if there is more than one variable with the * operator, it will raise a SyntaxError because only one variable can be used to unpack the remaining items in the list. if the * operator is not used, it will raise a ValueError because there are more items in the list than variables to unpack them into.

# a,b,c, *other, d = [1, 2, 3, 4, 5, 6]
# print(a)  # 1
# print(b)  # 2
# print(c)  # 3
# print(other)  # [4, 5] // it will unpack the remaining items in the list and assign them to the variable other as a list. if there are no remaining items in the list, it will assign an empty list to the variable other. if there is more than one variable with the * operator, it will raise a SyntaxError because only one variable can be used to unpack the remaining items in the list. if the * operator is not used, it will raise a      ValueError because there are more items in the list than variables to unpack them into.
# print(d)  # 6



############## None ##############

# if we want to represent the absence of a value or a null value, we can use None. None is a special constant in Python that represents the absence of a value or a null value. It is often used to indicate that a variable has no value or that a function does not return anything.


############## Dictionary ##############
# dictionary === object in js, associative array in php
# dictionary = {
#     "name": "Alice",
#     "age": 30,
#     "city": "New York"
# }

# user = {
#     "name": "Alice",
#     "age": 30,
#     "city": "New York",
#     "is_student": False,
#     "hobbies": ["reading", "traveling", "cooking"],
#     "education": {
#         "degree": "Bachelor's",
#         "major": "Computer Science",
#         "university": "XYZ University"
#     }
# }

# print(user["name"])  # Alice
# print(user["age"])  # 30
# print(user["city"])  # New York
# print(user["is_student"])  # False
# print(user["hobbies"])  # ['reading', 'traveling', 'cooking']
# print(user["education"])  # {'degree': "Bachelor's", 'major': 'Computer Science', 'university': 'XYZ University'}
# print(user["education"]["degree"])  # Bachelor's
# print(user["education"]["major"])  # Computer Science
# print(user['name1']) # This will raise a KeyError because 'name1' is not a key in the dictionary. To avoid this, we can use the get() method which returns None if the key is not found in the dictionary instead of raising an error.
# print(user.get('name1')) # None
# print(user.get('name1', 'Not Found')) # Not Found

# pyflakes is a static analysis tool for Python that checks for errors in Python code. It is designed to be fast and simple, and it focuses on finding common mistakes and potential issues in the code. Pyflakes checks for syntax errors, undefined names, unused imports, and other common issues that can lead to bugs in the code. It does not check for style or formatting issues, but it can be used in conjunction with other tools like PEP8 to ensure that the code follows best practices.

# user2 = dict(name="Bob", age=25, city="Los Angeles")
# print(user2)  # {'name': 'Bob', 'age': 25, 'city': 'Los Angeles'}



# user = {
#     "name": "Alice",
#     "age": 30,
#     "city": "New York",
#     "is_student": False,
#     "hobbies": ["reading", "traveling", "cooking"],
#     "education": {
#         "degree": "Bachelor's",
#         "major": "Computer Science",
#         "university": "XYZ University"
#     }
# }

# print('basket' in user)  # False
# print('name' in user)  # True

# print('name' in user.keys())  # True

# print('Alice' in user.values())  # True

# print(user.items())  # dict_items([('name', 'Alice'), ('age', 30), ('city', 'New York'), ('is_student', False), ('hobbies', ['reading', 'traveling', 'cooking']), ('education', {'degree': "Bachelor's", 'major': 'Computer Science', 'university': 'XYZ University'})])    


# user = {
#     "name": "Alice",
#     "age": 30,
#     "city": "New York",
#     "is_student": False,
#     "hobbies": ["reading", "traveling", "cooking"],
#     "education": {
#         "degree": "Bachelor's",
#         "major": "Computer Science",
#         "university": "XYZ University"
#     }
# }
# user.clear()
# print(user)  # {} because clear() removes all items from the dictionary and returns None    

# user2 = user.copy()
# print(user2)  # {} because copy() returns a new dictionary that is a copy of the original dictionary. since the original dictionary is empty, the copied dictionary is also empty.

# print(user.pop('age'))
# print(user)  # {'name': 'Alice', 'city': 'New York', 'is_student': False, 'hobbies': ['reading', 'traveling', 'cooking'], 'education': {'degree': "Bachelor's", 'major': 'Computer Science', 'university': 'XYZ University'}} because pop() removes the specified key from the dictionary and returns its value. if the key is not found in the dictionary, it raises a KeyError. if a default value is provided as the second argument to pop(), it returns the default value instead of raising an error when the key is not found in the dictionary.

# print(user.update({'age': 30}))
# print(user)  # {'name': 'Alice', 'city': 'New York', 'is_student': False, 'hobbies': ['reading', 'traveling', 'cooking'], 'education': {'degree': "Bachelor's", 'major': 'Computer Science', 'university': 'XYZ University'}, 'age': 30} because update() updates the dictionary with the key-value pairs from the provided dictionary or iterable of key-value pairs. it modifies the original dictionary in-place and returns None. if a key in the provided dictionary already exists in the original dictionary, its value will be updated with the new value. if a key in the provided dictionary does not exist in the original dictionary, it will be added to the original dictionary with its corresponding value. if the provided argument is not a dictionary or an iterable of key-value pairs, it will raise a TypeError.

# print(user.update({'ages': 31}))
# print(user)  # {'name': 'Alice', 'city': 'New York', 'is_student': False, 'hobbies': ['reading', 'traveling', 'cooking'], 'education': {'degree': "Bachelor's", 'major': 'Computer Science', 'university': 'XYZ University'}, 'age': 30, 'ages': 31}


############## Tuple ##############
# tuple === array in js, php but immutable 


############## Sets ##############
# sets are unordered collections of unique elements. they are useful for storing a collection of items where duplicates are not allowed and the order of items does not matter. sets are defined using curly braces {} or the set() constructor.

my_set = {1, 2, 3, 4, 5}
print(my_set)  # {1, 2, 3, 4, 5} because sets are unordered collections of unique elements. the order of items in a set is not guaranteed and may change each time the set is printed. if you want to maintain the order of items, you can use a list or a tuple instead of a set. if you want to create a set with duplicate items, the duplicates will be automatically removed and only unique items will be stored in the set. for example, if you create a set with the items {1, 2, 2, 3, 4, 5}, the resulting set will be {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set. if you want to create an empty set, you can use the set() constructor because using empty curly braces {} will create an empty dictionary instead of an empty set. for example, if you create a set with the items {}, the resulting set will be {} which is an empty dictionary, not an empty set. to create an empty set, you can use the set() constructor like this: empty_set = set() which will create an empty set that can be used to store unique items. if you want to create a set with duplicate items, you can use the set() constructor with a list or a tuple that contains duplicate items 

my_set = {1, 2, 3, 4, 5, 5, 5} 
print(my_set) # {1, 2, 3, 4, 5} because sets are unordered collections of unique elements. the duplicate items 5 will be automatically removed and only one instance of it will be stored in the set. if you want to create a set with duplicate items, you can use the set() constructor with a list or a tuple that contains duplicate items. for example, if you create a set with the items set([1, 2, 2, 3, 4, 5]), the resulting set will be {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set. if you want to create an empty set, you can use the set() constructor like this: empty_set = set() which will create an empty set that can be used to store unique items. if you want to create a set with duplicate items using the set() constructor with a list or a tuple that contains duplicate items, you can do it like this: my_set = set([1, 2, 2, 3, 4, 5]) which will create a set with the unique items {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set.

my_set = {1, 2, 3, 4, 5, 5, 5} 
my_set.add(100)
my_set.add(2)
print(my_set)  # {1, 2, 3, 4, 5, 100} because sets are unordered collections of unique elements. the duplicate items 5 will be automatically removed and only one instance of it will be stored in the set. when you add an item to a set using the add() method, if the item already exists in the set, it will not be added again because sets do not allow duplicate items. for example, if you add the item 2 to the set my_set which already contains the item 2, the resulting set will still be {1, 2, 3, 4, 5, 100} because the duplicate item 2 will not be added again and only one instance of it will be stored in the set. if you want to create a set with duplicate items, you can use the set() constructor with a list or a tuple that contains duplicate items. for example, if you create a set with the items set([1, 2, 2, 3, 4, 5]), the resulting set will be {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set. if you want to create an empty set, you can use the set() constructor like this: empty_set = set() which will create an empty set that can be used to store unique items. if you want to create a set with duplicate items using the set() constructor with a list or a tuple that contains duplicate items, you can do it like this: my_set = set([1, 2, 2, 3, 4, 5]) which will create a set with the unique items {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set.



# remove duplicates from a list using set
my_list = [1, 2, 2, 3, 4, 5, 5, 5]
my_set = set(my_list)  # {1, 2, 3, 4, 5} because sets are unordered collections of unique elements. the duplicate items 2 and 5 will be automatically removed and only one instance of each will be stored in the set. if you want to create a set with duplicate items, you can use the set() constructor with a list or a tuple that contains duplicate items. for example, if you create a set with the items set([1, 2, 2, 3, 4, 5]), the resulting set will be {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of
my_list = list(my_set)  # [1, 2, 3, 4, 5] because sets are unordered collections of unique elements. when you convert a set back to a list using the list() constructor, the resulting list will contain the unique items from the set in an arbitrary order. if you want to maintain the order of items, you can use a list or a tuple instead of a set. if you want to create a set with duplicate items, you can use the set() constructor with a list or a tuple that contains duplicate items. for example, if you create a set with the items set([1, 2, 2, 3, 4, 5]), the resulting set will be {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set. if you want to create an empty set, you can use the set() constructor like this: empty_set = set() which will create an empty set that can be used to store unique items. if you want to create a set with duplicate items using the set() constructor with a list or a tuple that contains duplicate items, you can do it like this: my_set = set([1, 2, 2, 3, 4, 5]) which will create a set with the unique items {1, 2, 3, 4, 5} because the duplicate item 2 will be removed and only one instance of it will be stored in the set. when you convert a set back to a list using the list() constructor, the resulting list will contain the unique items from the set in an arbitrary order. if you want to maintain the order of items, you can use a list or a tuple instead of a set.

my_set.clear()
my_set_copy = my_set.copy()  # creates a shallow copy of the set
print(my_set_copy)  # set() because my_set is now empty and my_set_copy is a copy of the empty set.
































