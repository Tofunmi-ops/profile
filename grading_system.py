# class work
# create a python program that prompts the user to enter a numerical score (0-100) and then displays the  corresponding letter grade (A, B, C, D, F) based on the predefined grading scale
# 90-100: A
# 80-89: B
# 70-79: C 
# 60-69: D 
# 0-59: F 

# name = (input("Enter your name"))
# score = int(input("enter the score"))

# if score >= 90 : 
#     grade = "A"
# elif score >= 80 :
#      grade = "B"
# elif score >= 70 :
#         grade = "C"
# elif score >= 60 :
#         grade = "D"
# elif score >= 0 :
#         grade = "F"
# else :
#        print ("invalid score")

# if score >0 and score <=100 :
#     print (f"your grade is {grade}")

# Assignment nested if statement
# create a program that will check if a user is eligable to vote and if they are eligible, check if they are registered to vote. 
# the program should ask the user to enter their name age and if they are registerd to vote (yes/no) 
# print a message that will tell the user if they are eligable to vote or not with their name, age and registration status.


# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# registered = input ("Are you registered to vote? (yes/no): ").lower()
                    
                   
# if age >= 18 :
#  if registered == yes : 
#         print (f"Hello {name}, you are {18} years old and registed to vote. you are eligable to vote")
# else :
#         print (f"Hello {name}, you are {20} years old but not registered to vote. you must register first")
# else :
# print (f"Hello {ana}, you are {17} years old and not eligable to vote yet. you must be 18 or older")

# Enter : your , name : name
# Enter your age : 18
# Are you registered to vote? (yes/no) : yes
# You are 18 years old and registered to vote. you are eligable to vote

# Enter your name : name
# Enter your age : 20
# Are you registered to vote? (yes/no) : no
# You are 20 years old but not registered to vote 

# Enter your name : name
# Enter your age : 17
# Are you registered to vote? (yes/no) : yes
# You are 17 years old and not eligable to vote

# correction

name = input("Enter your name")
age = int(input("enter your age:"))
reg_state = input("are registered true/false: ").lower()


voting_age = 18

if age < voting_age:
    print("you are eligable")
elif age >= voting_age:
        if reg_state == "true":
                print(f"{name} you are {age} yeares old and you are eligable to vote {reg_state} ")
        elif reg_state == "false":
                print(f"{name} you are {age} years old and you are not eligable to vote{reg_state} ")
        else: 
          print("invalid age")
      