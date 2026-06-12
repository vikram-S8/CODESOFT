contacts = []

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("\nContact Added Successfully!")


def view_contacts():
    if len(contacts) == 0:
        print("\nNo Contacts Found.")
    else:
        print("\n===== CONTACT LIST =====")
        for i, contact in enumerate(contacts, start=1):
            print(f"{i}. {contact['name']} - {contact['phone']}")


def search_contact():
    search = input("\nEnter Name or Phone Number to Search: ")

    found = False

    for contact in contacts:
        if search.lower() == contact["name"].lower() or search == contact["phone"]:
            print("\nContact Found")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}")
            found = True

    if not found:
        print("\nContact Not Found.")


def update_contact():
    phone = input("\nEnter Phone Number of Contact to Update: ")

    for contact in contacts:
        if contact["phone"] == phone:
            contact["name"] = input("Enter New Name: ")
            contact["phone"] = input("Enter New Phone Number: ")
            contact["email"] = input("Enter New Email: ")
            contact["address"] = input("Enter New Address: ")

            print("\nContact Updated Successfully!")
            return

    print("\nContact Not Found.")


def delete_contact():
    phone = input("\nEnter Phone Number of Contact to Delete: ")

    for contact in contacts:
        if contact["phone"] == phone:
            contacts.remove(contact)
            print("\nContact Deleted Successfully!")
            return

    print("\nContact Not Found.")


while True:
    print("\n===== CONTACT BOOK MENU =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == '1':
        add_contact()

    elif choice == '2':
        view_contacts()

    elif choice == '3':
        search_contact()

    elif choice == '4':
        update_contact()

    elif choice == '5':
        delete_contact()

    elif choice == '6':
        print("\nExiting Contact Book...")
        break

    else:
        print("\nInvalid Choice. Try Again.")