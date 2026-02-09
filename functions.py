# def say_hell0():
#     print("Hello, World!")

# say_hell0()


# parameters and arguments example
# parameters are the variables that are defined in the function definition, while arguments are the values that are passed to the function when it is called. For example, in the function definition def sayHello(name):, name is a parameter. When you call the function with sayHello("Alice"), "Alice" is an argument that is passed to the function and assigned to the parameter name. The function will then use the value of name to print "Hello, Alice!".

# # parameters
# def sayHello(name, emoji):
#     print(f"Hello, {name}! {emoji}")

# # arguments
# sayHello("Alice", "😊")  # Output: "Hello, Alice! 😊" because the function sayHello takes two parameters, name and emoji, and when it is called with the arguments "Alice" and "😊", the function will print a greeting message that includes the name and the emoji. The f-string is used to format the output string by embedding the values of name and emoji directly into the string. In this case, the output will be "Hello, Alice! 😊". You can call the function with different arguments to get different greetings. For example, sayHello("Bob", "👋") will output "Hello, Bob! 👋".


def greet(name, greeting):
    print(f"{greeting}, {name}!")
# positional arguments example
# greet("Alice", "Hello")  # Output: "Hello, Alice!" because the function greet takes two parameters, name and greeting, and when it is called with the arguments "Alice" and "Hello", the function will print a greeting message that includes the greeting and the name. The f-string is used to format the output string by embedding the values of greeting and name directly into the string. In this case, the output will be "Hello, Alice!". You can call the function with different arguments to get different greetings. For example, greet("Bob", "Hi") will output "Hi, Bob!".

# #  keyword arguments example
# greet(name="Alice", greeting="Hello")  # Output: "Hello, Alice!" because the function greet takes two parameters, name and greeting, and when it is called with the keyword arguments name="Alice" and greeting="Hello", the function will print a greeting message that includes the greeting and the name. The f-string is used to format the output string by embedding the values of greeting and name directly into the string. In this case, the output will be "Hello, Alice!". You can call the function with different keyword arguments to get different greetings. For example, greet(greeting="Hi", name="Bob") will output "Hi, Bob!".

# default parameters
# def greet(name, greeting="Hello"):
#     print(f"{greeting}, {name}!")

# greet("Alice")  # Output: "Hello, Alice!" because the function greet takes two parameters, name and greeting, where greeting has a default value of "Hello". When the function is called with the argument "Alice" for the name parameter and no argument for the greeting parameter, the function will use the default value of "Hello" for the greeting. The f-string is used to format the output string by embedding the values of greeting and name directly into the string. In this case, the output will be "Hello, Alice!". You can call the function with different arguments to get different greetings. For example, greet("Bob", "Hi") will output "Hi, Bob!" because it overrides the default value of greeting with "Hi".


# return statement
# def add(a, b):
#     return a + b


# methods vs functions
# -functions
# list()
# print()
# max()
# min()
# input()
# def my_function():
#     pass 

# - methods
# "hello".upper()
# "hello".lower()
# "hello".split()


# docstrings - 
# helpful for documenting what a function does and how to use it. A docstring is a string literal that is used to document a function, method, class, or module. It is typically placed immediately after the function definition and is enclosed in triple quotes (""" """). The docstring can provide information about the purpose of the function, its parameters, return value, and any other relevant details that can help users understand how to use the function effectively. For example:
# def greet(name):
#     """This function takes a name as an argument and prints a greeting message."""
#     print(f"Hello, {name}!")

# print(greet.__doc__)  # Output: "This function takes a name as an argument and prints a greeting message." because the __doc__ attribute of the function greet contains the docstring that describes what the function does. When you print greet.__doc__, it will display the docstring, which in this case is "This function takes a name as an argument and prints a greeting message.". Docstrings are a useful way to provide documentation for your functions, making it easier for other developers (or yourself in the future) to understand what the function does and how to use it.



# *args and **kwargs
# *args allows you to pass a variable number of non-keyword arguments to a function, while **kwargs allows you to pass a variable number of keyword arguments to a function. 
# For example:
# def my_function(*args, **kwargs):
#     print("Positional arguments:", args)
#     print("Keyword arguments:", kwargs)

# my_function(1, 2, 3, name="Alice", age=30)  # Output: "Positional arguments: (1, 2, 3)" and "Keyword arguments: {'name': 'Alice', 'age': 30}" because the function my_function takes a variable number of positional arguments using *args and a variable number of keyword arguments using **kwargs. When the function is called with the arguments 1, 2, 3 for the positional arguments and name="Alice", age=30 for the keyword arguments, the function will print the positional arguments as a tuple (1, 2, 3) and the keyword arguments as a dictionary {'name': 'Alice', 'age': 30}. You can call the function with different numbers of positional and keyword arguments to see how it handles them. For example, my_function("Hello", "World", greeting="Hi") will output "Positional arguments: ('Hello', 'World')" and "Keyword arguments: {'greeting': 'Hi'}".



































