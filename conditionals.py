# if else example
# if True:
#     print("This condition is true.")
# elif False:
#     print("This condition is false.")
# else:
#     print("This condition is neither true nor false.")

# ternary operator example
# can_message = "allow" if True else "deny"
# print(can_message)  # Output: "allow" because the condition is True. If the

# short-circuiting example
# if True or False:
#     print("This condition is true.")  # Output: "This condition is true." because the first condition is True, so the second condition is not evaluated due to short-circuiting. If the first condition were False, the second condition would be evaluated to determine the overall result of the expression. 

# if False and True:
#     print("This condition is false.")  # This line will not be executed because the first condition is False, so the second condition is not evaluated due to short-circuiting. If the first condition were True, the second condition would be evaluated to determine the overall result of the expression.

# logical operators example
#  and, or, >=, <=, ==, !=, not
# print(not True)  # Output: False because the not operator negates the value of True, resulting in False. If the value were False, the not operator would negate it to True. The not operator is a unary operator that takes a single operand and returns its logical negation.

# print(not(True))

# == vs is example ==> is checks if two variables refer to the same object in memory, while == checks if the values of the variables are equal. For example:
# a = [1, 2, 3]
# b = [1, 2, 3]
# print(a == b)  # Output: True because the == operator checks for value equality, and both lists have the same values. The == operator compares the contents of the lists and returns True if they are equal, regardless of whether they are the same object in memory.
# print(a is b)  # Output: False because the is operator checks for identity, and a and b are different objects in memory. The is operator returns True if both operands refer to the same object in memory, and False otherwise. In this case, a and b are two different list objects that happen to have the same values, so a is b evaluates to False. If you want to check if two variables refer to the same object in memory, you can use the is operator. If you want to check if two variables have the same value, you can use the == operator.    