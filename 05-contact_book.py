
contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contact = { "name": name, "phone": phone, "email": email, "address": address }

    contacts.append(contact)
    print("Contact added successfully!")

def view_contacts():
    if len(contacts) == 0:
        print("No contacts found!")

    else:
        for contact in contacts:
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])

def search_contact():
    search = input("Enter name or phone number: ").lower()

    found = False

    for contact in contacts:
        if search in contact["name"].lower() or search in contact["phone"]:
            print("\nContact Found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])
            found = True

    if not found:
        print("Contact not found!")

def update_contact():
    name = input("Enter the name of contact to update: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:

            print("1. Update Name")
            print("2. Update Phone")
            print("3. Update Email")
            print("4. Update Address")

            choice = input("Enter your choice: ")

            if choice == "1":
                contact["name"] = input("Enter new name: ")

            elif choice == "2":
                contact["phone"] = input("Enter new phone: ")

            elif choice == "3":
                contact["email"] = input("Enter new email: ")

            elif choice == "4":
                contact["address"] = input("Enter new address: ")

            else:
                print("Invalid choice!")
                return

            print("Contact updated successfully!")
            return

    print("Contact not found!")

def delete_contact():
    name = input("Enter the name of contact to delete: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            print("Contact deleted successfully!")
            return

    print("Contact not found!")

while True:

    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank you for using Contact Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
