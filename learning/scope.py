# global keyword
# The global keyword is used to declare that a variable inside a function is global (i.e., it exists in the global scope). This allows you to modify the variable outside of the function.

# total = 0
# def count():
#     global total
#     total += 1
#     return total

# count()
# count()
# print(count()) # Output: 3

# nonlocal keyword
# The nonlocal keyword is used to declare that a variable inside a nested function is not local to that function, but rather exists in the nearest enclosing scope (which is not the global scope). This allows you to modify the variable in the enclosing scope.

# def outer():
#     x = 'local'
#     def inner():
#         nonlocal x
#         x = 'nonlocal'
#         print('inner:', x)
#     inner()    
#     print('outer:', x)

# outer()
# Output:
# inner: nonlocal
# outer: nonlocal


# pure functions
# A pure function is a function that always produces the same output for the same input and has no side effects (i.e., it does not modify any external state). Pure functions are easier to test and debug because they do not depend on or modify any external state.

# def pure_function(x, y):
#     return x + y

# # Example usage:
# result1 = pure_function(2, 3)  # Output: 5
# result2 = pure_function(2, 3)  # Output: 5 (same output for the same input)
# print(result1, result2)  # Output: 5    


# def impure_function(x, y):
#     print(x + y) # not a pure function because it has a side effect (printing to the console)

# z = 0
# def impure_function(x):
#     global z 
#     z += x
#     print(z)

# impure_function(2)
# impure_function(3) # not a pure function because it modifies the global variable z


# map, filter, zip, and reduce
# map() - same as in php
# filter() - same as in php
# zip() - this function takes two or more iterables and returns an iterator that aggregates elements from each of the iterables. The resulting iterator produces tuples containing one element from each iterable.
# for example:
# list1 = [1, 2, 3]
# list2 = ['a', 'b', 'c']
# zipped = zip(list1, list2)
# print(list(zipped)) # Output: [(1, 'a'), (2, 'b'), (3, 'c')]
# reduce() - 







































