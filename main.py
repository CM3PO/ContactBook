import json
from datetime import datetime

def contact_book():
    """Complete contact management system with file persistence."""
    print("=== CONTACT BOOK ===")

    # Load existing contacts
    def load_contacts():
        try:
            with open("contacts.json", "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return {}
        except json.JSONDecodeError:
            print("⚠️  Contact file corrupted. Starting fresh.")
            return {}

    def save_contacts(contacts):
        try:
            with open("contacts.json", "w") as file:
                json.dump(contacts, file, indent=2)
            print("💾 Contacts saved successfully!")
        except Exception as e:
            print(f"⚠️  Error saving contacts: {e}")

    def add_contact(contacts):
        name = input("Enter name: ").strip().title()
        if name in contacts:
            print(f"⚠️  Contact '{name}' already exists!")
            return

        phone = input("Enter phone number: ").strip()
        email = input("Enter email: ").strip().lower()

        contacts[name] = {
            "phone": phone,
            "email": email,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        print(f"✅ Contact '{name}' added successfully!")

    def search_contacts(contacts):
        if not contacts:
            print("📝 No contacts found.")
            return

        search_term = input("Enter name to search: ").strip().lower()
        found = False

        for name, info in contacts.items():
            if search_term in name.lower():
                print(f"\n📞 {name}")
                print(f"   Phone: {info['phone']}")
                print(f"   Email: {info['email']}")
                print(f"   Added: {info['created']}")
                found = True

        if not found:
            print(f"❌ No contacts found matching '{search_term}'")

    def display_all_contacts(contacts):
        if not contacts:
            print("📝 No contacts found.")
            return

        print(f"\n{'='*50}")
        print(f"ALL CONTACTS ({len(contacts)} total)")
        print(f"{'='*50}")

        for name, info in sorted(contacts.items()):
            print(f"📞 {name}")
            print(f"   Phone: {info['phone']}")
            print(f"   Email: {info['email']}")
            print(f"   Added: {info['created']}")
            print()

    def delete_contact(contacts):
        if not contacts:
            print("📝 No contacts to delete.")
            return

        name = input("Enter name to delete: ").strip().title()
        if name in contacts:
            confirm = input(f"Delete '{name}'? (y/n): ").lower()
            if confirm == 'y':
                del contacts[name]
                print(f"🗑️  Contact '{name}' deleted.")
            else:
                print("❌ Deletion cancelled.")
        else:
            print(f"❌ Contact '{name}' not found.")

    # Main program
    contacts = load_contacts()
    print(f"📚 Loaded {len(contacts)} contacts.")

    while True:
        # Debugging: print to see if we reach the menu
        print(f"\n{'='*30}")
        print("CONTACT BOOK MENU")
        print(f"{'='*30}")
        print("1. Add Contact")
        print("2. Search Contacts")
        print("3. View All Contacts")
        print("4. Delete Contact")
        print("5. Exit")

        try:
            choice = int(input("Choose option (1-5): "))

            if choice == 1:
                add_contact(contacts)
            elif choice == 2:
                search_contacts(contacts)
            elif choice == 3:
                display_all_contacts(contacts)
            elif choice == 4:
                delete_contact(contacts)
            elif choice == 5:
                save_contacts(contacts)
                print("👋 Goodbye! ")
                break
            else:
                print("❌ Invalid option. Please choose 1-5.")

        except ValueError:
            print("❌ Please enter a valid number.")
        except KeyboardInterrupt:
            print("\n💾 Saving contacts before exit...")
            save_contacts(contacts)
            break

# Calls the function to run the contact book
if __name__ == "__main__":
    contact_book()
