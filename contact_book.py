contacts ={}
FILE_NAME="contacts.txt"
def load_contacts():
    """Loads contacts from the file into the dictionary. """
try:
    with open(FILE_NAME, "r") as f:
        for line in f:
            # remove whitespace and split the line at the comma
            name,phone = line.strip().split(",")
            contacts[name] = phone
    print(f"Loaded{len(contacts)} contacts from {FILE_NAME}") 
except FileNotFoundError:
        print("contact file not found. Starting with an empt5y list.")

except Exception as e:
    print(f"An error occured loading contacts:{e}")

    def save_contacts():
        """Saves the current contacts dictionary to the file."""
        with open(FILE_NAME, "w") as f:
            for name, phone in contacts.items():
                f.write(f"{name},{phone}\n")
        print(f"Saved{len(contacts)} contacts to {FILE_NAME}.")
# main application

load_contacts()

while True:
    print("\n---contact book menu---")
    print("1. view all contacts")
    print("2. add contacts")
    print("3.remove contacts")
    print("4. save and exit")

    choice = input("Enter your choice(1-4)") 
    if choice == '1':
        if not contacts:
            print("Your contact book is empty.")
        else:
            print("n---Your contacts---")
        for name, phone in contacts.items():
            print(f"Name:{name},Phone:{phone}")

    elif choice == '2':
        name = input("Enter the contact's name: ")
        phone = input("Enter the contact's phone number:")
        contacts[name] = phone
        print(f"Added {name} to your contacts.")      

    elif choice == '3':
        name = input("Enter the name of the contact to remove: ")
        if name in contacts:
            del contacts[name]
            print(f"Removed{name} from your contacts.")
        else:
            print(f"{name}was not found in your contacts.")
    elif choice == '4':
        save_contacts()
        print("Goodbye!")       
        break

    else:
        print("Invalid choice.Please enter a number 1 and 4.")
