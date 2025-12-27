#  classwork
# ATM machine simulation using only loops and conditional statement. take user input 
# 1, check the pin verification
# 2, check account balance 
# 3, deposit money 
# 4, withdraw money
# 5, exit

pin = 0000
balance = 3000
user_pin = input("enter your 4 digit pin: ")

while True:
   if user_pin == pin :
        print("pin verification successful!\n")
        print ("1, check account balance ")
        print ("2, deposit money ")
        print ("3, withdraw money ")
        print ("4,  exit ")
        break
   else:
       print("incorrect pin. try again.\n")
       break
    


# choice = input("enter your choice (1-4): ")
# if choice == "1":
#    print(f"your balance is:{balance}\n")
# elif choice == "2":
#     deposit = int(input("enter amount to deposit: "))
#     if deposit >0:
#         balance +=deposit
#         print(f"${deposit} deposited sucessfully.")
        
# else:
#     choice = input("withdraw money")
#     print(f"withdraw money")        
#     print(f"not enough cash ")




pin = 2222
balance = 3900
user_pin = input("enter your four digit pin")
while True:
    if user_pin == pin:
        print("verification successful!\n")
print("1, check account balance")
print("2,deposit money ")
print("3, send money")
print("4, exit")









