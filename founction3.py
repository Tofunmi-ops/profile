# lambda function: is a small anonymous fuction that can take any number of arguments but can only have one expression.it is often used for short, throwaway fuctions that are not reused elsewhere in the code. and they primarily used for short and simple operations where a full def would be too much, they are often passed as argument to highr=er order functions like nap,filter,and sorted.

# add =lambda x, y: x+y
# print (add(10 , 5))
# is_even = lambda x: x % 3 == 0
# print(is_even(7))
# is_min = lambda a, b: a if a < b else b
# print(is_min(10 , 5))

# say_hello = lambda: "hello world"
# print(f"no argument: {say_hello()}")


# # error handling with exception
# # this situations often called runtime error and can cause the program to crash. python exception handling mechanism provides a structured way to deal with these errors and prevent the program to crash

# # syntax error: these occurs when the python interpreter encounters code that does not conform to the correct syntax of the language. this can be due to misspelled keywords, missing colons, parentheses, or other syntax elements.

# if x > 5
#    print("x is greater than 5")

# #    runtime error: these occurs during the execution of a program even if the syntax is correct they indicate that something unexpected happened.

# the try-except block is fundament construct for handling exception in python 
# try:
# #    your code that might raise an exception 
# except exceptionType:
# #    code to handle the exception

# # example

# try:
#    num1 = int(input("enter a number"))
#    num2 = int(input("enter another number"))
#    result = num1 + num2
#    print(f"the sum is {result}")
# except ValueError:
#    print("invalid input. please enter a valid number. ")
# except ZeroDivisionError:
#       print("error: division by zero is not allowed. ")

#     # haandling multiple exception
#     try:
#      value = int(input("enter some value: "))
#      print(5/value) 
# except (ValueError,ZeroDivisionError):
#     print("invalid input. or division by ero occured") 


# try:
#     my_list = [1,2,3,4,5] 
#     index = int(input('enter an index: '))
#     print(my_list[index])
# except ValueError:
#     print("please enter a valid number")
# except IndexError:
#     print('index out of range')
# except Exception as e:  catching a generic exception as a last resort 
