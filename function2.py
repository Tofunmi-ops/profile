# getting data out of a function 

# we need a function to calculate the value and give it back to us so we can use it elsewhere in our code.
# this is done by using the keyword "return"
# the return value is the value that a fuction sends back to the part of the code that called it, this value can be store in a variable or used directly in another expression.

# example
# def add_number(num1,num2):
#     total = num1 + num2 
#     return total
# sum_total = add_number(5,23)
# print(sum_total)

# # we can call the return value
# double_sum = sum_total * 2
# print(double_sum)

# example
# def diff_number(a,b):
#     result = a - b
#     return result
# diff_result = diff_number(10,2)
# print(diff_result)

# def sum_number(a):
#     result1 = a + diff_result
#     return result1
# sum = sum_number(10)
# print (sum)
# reading = float(input("enter your reading: "))
# def temp_value (temp):
#     cal = temp + reading
#     return cal 
# temp_result = temp_value (2.5)
# print (temp_result)

# def temp_state ():
#     if temp_result <=18:
#      print ("cold")
#     else:
#      print ("hot")
# temp_state()

# weather = float(input("enter your weather: "))
# def temp_value (temp):
#     cal = temp + weather
#     return cal 
# temp_result = temp_value (2.7)
# print (temp_result)

# def temp_state ():
#     if temp_result >=20.5:
#      print ("summer")
#     else:
#      print ("winter")
# temp_state()

# def temp_value ():
#    if temp_state <=20.5:
#       print ("too high")
#    else:
#       print ("too low")

# profit = float(input("enter your profit: "))
# def profit_value (average):
#     cal = profit + average
#     return cal 
# profit_result = profit_value (0.7)
# print (profit_result)

# def profit_state ():
#      if profit_result <=19.6:
#           print ("loss")
#      else:
#           print ("gain")
#      return profit_state
# profit_state()


# def profit_value ():
#      if profit_state == "loss":
#           print("in debt")
#      else:
#           print("good standing") 
# profit_value()



# assignment
# unit converter
# create a function that convert celsius to fahrenheit the F = (c x 9/5) + 32 and also another fuction for fahrenheit to celsius c = (f - 32)* 5/9
# kilometer to miles and miles to kiometer km = miles* 0.62137119, miles = km/ 0.62137119


# function to convert celsius to fahrenheit
def celsius_to_fahrenheit(c):
     f = (c* 9/5) + 32
     return f
# function to convert fahrenheit  to celsius
def fahrenheit_to_celsius(f):
     c = (f - 32)* 5/9
     return c
celsius_value = 25
fahrenheit_value = 77
celsius_to_fahrenheit(celsius_value)
print(f"{celsius_value} ℃ ={fahrenheit_value:.2f} ℉")
fahrenheit_value = 77
celsius_value = 25
fahrenheit_to_celsius(fahrenheit_value)
print(f"{fahrenheit_value} f = {celsius_value:.2f} ℃")