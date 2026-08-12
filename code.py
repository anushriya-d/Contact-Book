import json
import os

FILENAME = "contacts.json"

def load_contacts():
    if not os.path.exists("contacts.json"):
        return[]
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_contacts(contacts):
    with open(FILENAME,"w") as file :
        json.dump(contacts,file , indent =4)

def add_contacts(contacts):
    name= input("Enter the name: ")
    phone= input("Enter the phone no. : ")
    email= input("Enter the email: ")
    address= input("Enter the address: ")

    id = max([c["id"] for c in contacts], default=0) + 1

    new_contact = {
        "id": id,
        "name" : name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(new_contact)
    save_contacts(contacts)
    print("Contact added successfully!\n")

def search_contacts(contacts):
    keyword = input("Enter name or phone to search: ").lower()
    found = False

    for c in contacts:
        if keyword in c["name"].lower() or keyword in c["phone"]:
            print(f"ID: {c['id']} | Name: {c['name']} | Phone: {c['phone']} | Email: {c['email']} | Address: {c['address']}")
            found = True

    if not found:
        print("No matching contact found!")

def update_contact(contacts):
    target_id = input("Enter ID of contact to update: ")

    for c in contacts:
        if str(c["id"]) == target_id:
            print("Leave blank to keep the existing value.")

            new_name = input(f"New name ({c['name']}): ")
            new_phone = input(f"New phone ({c['phone']}): ")
            new_email = input(f"New email ({c['email']}): ")
            new_address = input(f"New address ({c['address']}): ")

            if new_name.strip() != "":
                c["name"] = new_name
            if new_phone.strip() != "":
                c["phone"] = new_phone
            if new_email.strip() != "":
                c["email"] = new_email
            if new_address.strip() != "":
                c["address"] = new_address

            save_contacts(contacts)
            print("Contact updated successfully!\n")
            return

    print("Contact with this ID not found.\n")

def delete_contact(contacts):
    target_id = input("Enter ID of contact to delete: ")

    for c in contacts:
        if str(c["id"]) == target_id:
            confirm = input(f"Are you sure you want to delete '{c['name']}'? (y/n): ")
            if confirm.lower() == "y":
                contacts.remove(c)
                save_contacts(contacts)
                print("Contact deleted successfully!\n")
            else:
                print("Delete cancelled.\n")
            return

    print("Contact with this ID not found.\n")

def show_all_contacts(contacts):
    if not contacts:
        print("No contacts found.\n")
        return
    for c in contacts:
        print(f"ID: {c['id']} | Name: {c['name']} | Phone: {c['phone']} | Email: {c['email']} | Address: {c['address']}")
    print()

def main ():
    contacts = load_contacts()

    print("Loaded contacts count:", len(contacts))

    while True:
        print("--------------------CONTACT BOOK--------------------")
        print("1. Add Contact")
        print("2. Show All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contacts(contacts)
        elif choice == "2":
            show_all_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()