# comprehensions.py

# List comprehension
# set comprehension
# dict comprehension

# List comprehension
# squares = [x**2 for x in range(10)]
# print(squares) # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
# my_list = [char for char in 'hello']
# my_list2 = [num for num in range(0, 10)]
# my_list3 = [num**2 for num in range(0, 10)]
# my_list4 = [num**2 for num in range(0, 10) if num % 2 == 0]
# print(my_list) # Output: ['h', 'e', 'l', 'l', 'o']
# print(my_list2) # Output: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(my_list3) # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
# print(my_list4) # Output: [0, 4, 16, 36, 64]


# set comprehension # everything is the same as list comprehension but with curly braces instead of square brackets
# my_set = {char for char in 'hello'}
# print(my_set) # Output: {'h', 'e', 'l', 'o'} # Note: sets do not allow duplicate values, so 'l' only appears once in the set


# dict comprehension # everything is the same as list comprehension but with curly braces and a key-value pair instead of just a value

# my_dict = {num: num**2 for num in range(10)}
# print(my_dict) # Output: {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

some_list = ['a', 'b', 'c', 'd', 'b', 'm', 'n', 'n']

duplicates = [char for char in some_list if some_list.count(char) > 1]
print(list(set(duplicates))) # Output: {'b', 'n'}













