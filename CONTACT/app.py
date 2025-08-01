contacts = {}

def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()
    
    if name in contacts:
        print("Contact already exists. Try updating it instead.\n")
        return
    
    contacts[name] = {
        "Phone": phone,
        "Email": email,
        "Address": address
    }
    print(f"{name} added successfully.\n")

def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts available.\n")
        return
    for name, info in contacts.items():
        print(f"Name: {name}, Phone: {info['Phone']}, Email: {info['Email']}, Address: {info['Address']}")
    print()

def search_contact():
    print("\n--- Search Contact ---")
    key = input("Search by name or phone: ").strip().lower()
    found = False
    for name, info in contacts.items():
        if key == name.lower() or key == info["Phone"]:
            print(f"Found Contact: {name}")
            print(f"Phone: {info['Phone']}")
            print(f"Email: {info['Email']}")
            print(f"Address: {info['Address']}\n")
            found = True
            break
    if not found:
        print("Contact not found.\n")

def update_contact():
    print("\n--- Update Contact ---")
    name = input("Enter the name of the contact to update: ").strip()
    if name in contacts:
        print(f"Current info - Phone: {contacts[name]['Phone']}, Email: {contacts[name]['Email']}, Address: {contacts[name]['Address']}")
        phone = input("Enter new phone number (leave blank to keep current): ").strip()
        email = input("Enter new email (leave blank to keep current): ").strip()
        address = input("Enter new address (leave blank to keep current): ").strip()
        
        if phone:
            contacts[name]["Phone"] = phone
        if email:
            contacts[name]["Email"] = email
        if address:
            contacts[name]["Address"] = address
        
        print(f"{name} updated successfully.\n")
    else:
        print("Contact not found.\n")

def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter the name of the contact to delete: ").strip()
    if name in contacts:
        confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()
        if confirm == 'y':
            del contacts[name]
            print(f"{name} deleted.\n")
        else:
            print("Deletion canceled.\n")
    else:
        print("Contact not found.\n")

def main_menu():
    while True:
        print("\n======= Contact Management System =======")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ").strip()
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
            print("Exiting Contact Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

# Run the program
if __name__ == "__main__":
    main_menu()
