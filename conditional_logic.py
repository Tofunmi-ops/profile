# nested if statement/conditional statement
# nested conditions account when one if/elif/else statement is placed inside another if/elif/else
# if/elif/else block. this allows for more granuler/complex decision making processes,
# where a secondry condition depends on the outcome of a primary decision.

# example: a movie theater might have different ticket prices based on age and then
# futher conditions are needed.
# nested loops:
# it is just like conditional statements, loops can also be nested. it occurs when one loop is placed inside another loop. the inner loop completes all its lterations for each single lteration of the outer loop

# print ("multiplication table (1-3):")
# for i in range (1-4): outer loop
# for j in range (1-4): inner loop for colums
# print(f"{i}"{j}= {i*j}\t",end" ") \t tab spacing
       

# age = int(input("Enter your age"))
# day = input("enter the day (weekdays/weekend)").lower()

# ticket_price = 0

# if age < 12:
#     if day == "weekday":
#         ticket_price = 1000
#     elif day == "weekend":
#         ticket_price = 1500
#     else:
#       print("invalid day entered")
# elif age >= 12 and age < 65:
#     if day == "weekday":
#         ticket_price = 2000
#     elif day == "weekend":
#         ticket_price = 2500
#     else:
#       print("invalid day entered")
# elif age >= 65 and age < 120:
#     if day == "weekday":
#         ticket_price = 3000
#     elif day == "weekend":
#         ticket_price = 3500
#     else:
#       print("invalid day entered")
# else:
#     print("invalid age")

# if ticket_price > 0:
#     print(f"you tickect_price: ${ticket_price}")

# stature = input("enter your stature:")
# if stature == "tall":
#     print("the guy is tall")
# else:
#     print("the guy is short")

mood = input("enter your mood ")
if mood == "smile":
        print("you are happy")
else:
        print("you are sad")