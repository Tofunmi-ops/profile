# create a python script named weather_advice.py. this script will ask the user about the current weather conditions and provide clothing recommendations based on the input. this task aims to demonstrate the use of if,elif and else. 
# prompt user for weather input
 
# weather_advice.
weather = input("Whats the weather like today?(sunny/rainy/cold):").lower()
if weather == "sunny":
    print("wear a t-shirt and sunglasses")
elif weather == "rainy":
    print("Dont forget your umbrella and your raincoat")
elif weather == "cold":
    print("Make sure to wear a warm coat and a scarf")
else:
    print("sorry, i dont have recommendations for this weather")



# classroom
# colour = input("What is your favourite colour?red/green/blue")
# if colour == "red":
#     print("i love red hoodie")
# elif colour == "green":
#     print("it like the forest")
# elif colour == "blue":
#     print("it like the ocean")
# else:
#     print("not on the list")
# if colour == "is not on the list it invalid":
#     print("invalid colour")