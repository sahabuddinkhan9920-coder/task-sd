import json
import os

FILE = "contacts.json"

# Load existing contacts
def load_contacts():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)

# Add new contact
def add_contact(contacts):
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })
    save_contacts(contacts)
    print("✔ Contact added successfully!\n")

# View contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts available.\n")
        return

    print("\n📒 Contact List:")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")
    print()

# Edit a contact
def edit_contact(contacts):
    view_contacts(contacts)
    choice = int(input("Enter contact number to edit: ")) - 1

    if 0 <= choice < len(contacts):
        print("Leave blank if you don't want to change.")
        name = input("New Name: ") or contacts[choice]["name"]
        phone = input("New Phone: ") or contacts[choice]["phone"]
        email = input("New Email: ") or contacts[choice]["email"]

        contacts[choice] = {"name": name, "phone": phone, "email": email}
        save_contacts(contacts)
        print("✔ Contact updated!\n")
    else:
        print("❌ Invalid contact number!\n")

# Delete contact
def delete_contact(contacts):
    view_contacts(contacts)
    choice = int(input("Enter contact number to delete: ")) - 1

    if 0 <= choice < len(contacts):
        contacts.pop(choice)
        save_contacts(contacts)
        print("🗑 Contact deleted!\n")
    else:
        print("❌ Invalid contact number!\n")

# Main Menu
def main():
    contacts = load_contacts()

    while True:
        print("""
===== CONTACT MANAGEMENT SYSTEM =====
1. Add Contact
2. View Contacts
3. Edit Contact
4. Delete Contact
5. Exit
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice! Try again.\n")

main()
