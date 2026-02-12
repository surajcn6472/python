# for
# for item in [1,2,3,4,5]:
#     print(item)  # Output: 1, 2, 3, 4, 5 because the for loop iterates over each item in the list and prints it. The for loop is a control flow statement that allows you to execute a block of code repeatedly for each item in a sequence (such as a list, tuple, or string). In this case, the for loop iterates over the list [1, 2, 3, 4, 5] and prints each item on a new line.

# for item in {1,2,3,4,5}:
#     print(item)  # Output: 1, 2, 3, 4, 5 because the for loop iterates over each item in the list and prints it. The for loop is a control flow statement that allows you to execute a block of code repeatedly for each item in a sequence (such as a list, tuple, or string). In this case, the for loop iterates over the list [1, 2, 3, 4, 5] and prints each item on a new line.

# for item in (1,2,3,4,5):
#     print(item)  # Output: 1, 2, 3, 4, 5 because the for loop iterates over each item in the list and prints it. The for loop is a control flow statement that allows you to execute a block of code repeatedly for each item in a sequence (such as a list, tuple, or string). In this case, the for loop iterates over the list [1, 2, 3, 4, 5] and prints each item on a new line.

# for item in "Hello there":
#     print(item)  # Output: 1, 2, 3, 4, 5 because the for loop iterates over each item in the list and prints it. The for loop is a control flow statement that allows you to execute a block of code repeatedly for each item in a sequence (such as a list, tuple, or string). In this case, the for loop iterates over the list [1, 2, 3, 4, 5] and prints each item on a new line.

# iterable example
#  list, set, tuple, string, dictionary 

# user = {
#     "name": "John",
#     "age": 30,
#     "city": "New York"
# }

# for item in user:
#     print(item)  # Output: name, age, city because the for loop iterates over each key in the dictionary and prints it. The for loop is a control flow statement that allows you to execute a block of code repeatedly for each item in a sequence (such as a list, tuple, or string). In this case, the for loop iterates over the keys of the dictionary user and prints each key on a new line. If you want to access the values of the dictionary instead of the keys, you can use the items() method of the dictionary like this: for key, value in user.items(): print(value) which will output John, 30, New York because the items() method returns a view object that displays a list of dictionary's key-value pairs as tuples. The for loop iterates over these tuples and unpacks them into key and value variables, allowing you to access both the keys and values of the dictionary.

# for item in user.items():
#     print(item)  # Output: ('name', 'John'), ('age', 30), ('city', 'New York') because the for loop iterates over each key-value pair in the dictionary and prints it as a tuple. The items() method of the dictionary returns a view object that displays a list of dictionary's key-value pairs as tuples. The for loop iterates over these tuples and prints each tuple on a new line. If you want to access the keys and values separately, you can unpack the tuples like this: for key, value in user.items(): print(key, value) which will output name John, age 30, city New York because the for loop unpacks each tuple into key and value variables, allowing you to access both the keys and values of the dictionary separately.

# for item in user.values():
#     print(item)  # Output: John, 30, New York because the for loop iterates over each value in the dictionary and prints it. The values() method of the dictionary returns a view object that displays a list of all the values in the dictionary. The for loop iterates over these values and prints each value on a new line. If you want to access the keys and values together, you can use the items() method of the dictionary like this: for key, value in user.items(): print(key, value) which will output name John, age 30, city New York because the items() method returns a view object that displays a list of dictionary's key-value pairs as tuples. The for loop iterates over these tuples and unpacks them into key and value variables, allowing you to access both the keys and values of the dictionary separately.

# for key, value in user.items():
#     print(key, value)  # Output: name John, age 30, city New York because the for loop iterates over each key-value pair in the dictionary and unpacks it into key and value variables, allowing you to access both the keys and values of the dictionary separately. The items() method of the dictionary returns a view object that displays a list of dictionary's key-value pairs as tuples. The for loop iterates over these tuples and unpacks them into key and value variables, which are then printed on a new line.


#  range example

# for i in range(0, 5, 1):
#     print(i)  # Output: 0, 1, 2, 3, 4 because the range() function generates a sequence of numbers from the start value (0) to the end value (5) with a step value of 1. The for loop iterates over this sequence and prints each number on a new line. The range() function is often used in for loops to specify the number of iterations or to generate a sequence of numbers for various purposes. In this case, the for loop will execute 5 times, printing the numbers 0 through 4.   

# for i in range(5):
#     print(i)  # Output: 0, 1, 2, 3, 4 because the range() function generates a sequence of numbers from the start value (0) to the end value (5) with a default step value of 1. The for loop iterates over this sequence and prints each number on a new line. The range() function is often used in for loops to specify the number of iterations or to generate a sequence of numbers for various purposes. In this case, the for loop will execute 5 times, printing the numbers 0 through 4.

# for i in range(10, 0, -1):
#     print(i)  # Output: 10, 9, 8, 7, 6, 5, 4, 3, 2, 1 because the range() function generates a sequence of numbers from the start value (10) to the end value (0) with a step value of -1. The for loop iterates over this sequence and prints each number on a new line. The range() function is often used in for loops to specify the number of iterations or to generate a sequence of numbers for various purposes. In this case, the for loop will execute 10 times, printing the numbers 10 through 1 in descending order.   

# for i in range(10, 0, -2):
#     print(i)  # Output: 10, 8, 6, 4, 2 because the range() function generates a sequence of numbers from the start value (10) to the end value (0) with a step value of -2. The for loop iterates over this sequence and prints each number on a new line. The range() function is often used in for loops to specify the number of iterations or to generate a sequence of numbers for various purposes. In this case, the for loop will execute 5 times, printing the numbers 10, 8, 6, 4, and 2 in descending order.

# list(range(5))  # [0, 1, 2, 3, 4] because the range() function generates a sequence of numbers from the start value (0) to the end value (5) with a default step value of 1. The list() constructor converts this sequence into a list. The range() function is often used in for loops to specify the number of iterations or to generate a sequence of numbers for various purposes. In this case, the range() function generates the numbers 0 through 4, and the list() constructor creates a list containing these numbers.


# enumerate example

# for index, item in enumerate(["a", "b", "c"]):
#     print(index, item)  # Output: 0 a, 1 b, 2 c because the enumerate() function adds a counter to an iterable and returns it as an enumerate object. The for loop iterates over this enumerate object and unpacks each item into index and item variables. The index variable contains the current index of the item in the iterable, starting from 0, and the item variable contains the value of the item itself. In this case, the for loop will execute 3 times, printing the index and corresponding item on a new line for each iteration.   


# while loop example

# i = 0
# while i < 5:
#     print(i)  # Output: 0, 1, 2, 3, 4 because the while loop continues to execute as long as the condition (i < 5) is true. The loop starts with i equal to 0 and prints its value. After each iteration, i is incremented by 1 (i += 1), so the loop will execute until i reaches 5. When i becomes 5, the condition (i < 5) will evaluate to false, and the loop will terminate. Therefore, the output will be the numbers from 0 to 4, each printed on a new line.
#     i += 1


# i = 0
# while i<50:
#     print(i)
#     i+=1
#     break
# else: # else block of a while loop is executed only if the loop terminates normally (i.e., when the condition becomes false). If the loop is terminated by a break statement, the else block will not be executed. In this case, since the break statement is used to exit the loop immediately when i is less than 50, the else block will not be executed. If you want to execute some code after the loop regardless of whether it was terminated by a break statement or not, you can place that code outside of the loop instead of using an else block.
#     print("Loop ended without break")  # This line will not be executed because the break statement is used to exit the loop immediately when i is less than 50. The else block of a while loop is executed only if the loop terminates normally (i.e., when the condition becomes false). In this case, since the break statement is used, the loop will terminate prematurely, and the else block will not be executed. If you want to execute some code after the loop regardless of whether it was terminated by a break statement or not, you can place that code outside of the loop instead of using an else block.


# while True:
#     response = input("Say something (type 'exit' to quit): ")
#     if response.lower() == 'exit':
#         print("Goodbye!")
#         break  # This line will exit the loop when the user types 'exit'. The while loop will continue to execute indefinitely until the break statement is encountered. When the user types 'exit', the condition response.lower() == 'exit' will evaluate to true, and the break statement will be executed, causing the loop to terminate and the program to print "Goodbye!" before exiting. If the user types anything other than 'exit', the loop will continue to prompt for input until 'exit' is entered.


for item in [1,2,3,4]:
    if item == 2:
        continue  # This line will skip the rest of the loop body for the current iteration when item is equal to 2. The for loop will continue to the next iteration without executing any code that follows the continue statement for that iteration. In this case, when item is equal to 2, the continue statement will be executed, and the loop will skip printing the value of item for that iteration. Therefore, the output will be 1, 3, and 4, each printed on a new line, while 2 will be skipped and not printed.
    print(item)


for item in [1,2,3,4]:
    pass  # This line is a placeholder that does nothing. The pass statement is used when a statement is required syntactically but you do not want to execute any code. In this case, the for loop will iterate over the list [1, 2, 3, 4], but since the body of the loop contains only the pass statement, no output will be produced and the loop will effectively do nothing for each iteration. The pass statement can be useful when you are writing code that is not yet complete or when you want to create a minimal implementation of a function or class without adding any functionality yet.
