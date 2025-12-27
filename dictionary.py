# create an empty dictionary
# phone_book = {}
# print(type(phone_book))

# # create a dictionary with items 
# phone_book = {"Alice":"555-1234", "Bob":"555-5678", "charlie":"555-9999"}
# print(phone_book)

# # access
# print(phone_book["Bob"])

# add a new entry
# phone_book["David"]="555-1111"
# print(phone_book)

# modify an existing entry
# phone_book["Alice"]="555-0000"
# print(phone_book["Alice"])

# pop
# remove
# del phone_book["charlie"]
# print(phone_book)

# davids_number = phone_book.pop("David")
# print(davids_number)
# print(phone_book)

# checking
# if "Alice" in phone_book:
#     print("Alice is in the phone book.")
    
# if "Eve" not in phone_book:
#     print("Eve is not in the phone book.")

# looping
# for x in phone_book:
#     print(x)

# look through values
# for y in phone_book.values():
#     print(y)
    
    # both keys and values
# for x,y in phone_book.items():
#     print(f"{x}'s phone number is {y}")

    # it can create different data types

# create a set
# unique_numbers = {1,2,3,4,4,4}
# print(unique_numbers)
# print(type(unique_numbers))

# to create an empty set
# empty_set = set()
# empty_dict = {} this creates an empty dictionary

# my_list = ["apple","banana","apple","orange","banana"]
# unique_fruits = set(my_list)
# # print(unique_fruits)

# unique_fruits.add("grape")
# print(unique_fruits)
# unique_fruits.remove("apple")
# print(unique_fruits)

set_a = {1,2,3,4}
set_b = {3,4,5,6}
# union
print(set_a| set_b)

# intersection
print(set_a&set_b)

# difference
print(set_a-set_b)
print(set_b-set_a)


# with open("shopping_list.txt","w") as f:
#   f.write("milk\n")
#   f.write("eggs\n")
#   f.write("bread\n")
# #   add
# with open("shopping_list.txt","a") as f:
#   f.write("apples\n")

# print("my shopping list")
# try:
#   with open("shopping_list.txt","r") as f:
#     for line in f:
#       print(line.strip())
# except FileNotFoundError:
#   print("File Not Found.Could not read list.")