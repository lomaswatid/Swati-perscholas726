# Contact Book Project
# This program allows users to add, view, search, and delete contacts.
# Contacts are stored in a dictionary where:
# key = contact name
# value = phone number


def add_contact(contacts):
    """Add a new contact to the contact book."""

    name = input("Enter contact name: ").strip()

    # Check whether the contact already exists
    if name in contacts:
        print(f"{name} already exists in the Contact Book.")
        return

    phone = input("Enter phone number: ").strip()

    # Validate phone number
    if not phone.isdigit():
        print("Invalid phone number. Please enter numbers only.")
        return

    if len(phone) < 7 or len(phone) > 15:
        print("Invalid phone number. Phone number should contain 7-15 digits.")
        return

    contacts[name] = phone

    print(f"{name} was added successfully.")


def view_contacts(contacts):
    """Display all contacts."""

    if not contacts:
        print("The Contact Book is empty.")
        return

    print("\n--- All Contacts ---")

    # sorted() displays the names alphabetically
    for name in sorted(contacts):
        print(f"Name: {name}")
        print(f"Phone: {contacts[name]}")
        print("--------------------")


def search_contact(contacts):
    """Search for a contact by full or partial name."""

    search_name = input("Enter a name to search for: ").strip().lower()

    found = False

    for name, phone in contacts.items():

        # Allows partial searches and ignores uppercase/lowercase differences
        if search_name in name.lower():
            print("\nContact Found:")
            print(f"Name: {name}")
            print(f"Phone: {phone}")
            found = True

    if not found:
        print("No matching contact was found.")


def delete_contact(contacts):
    """Delete a contact from the Contact Book."""

    name = input("Enter the name of the contact to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print(f"{name} was deleted successfully.")
    else:
        print(f"{name} was not found in the Contact Book.")


def display_menu():
    """Display the Contact Book menu."""

    print("\n===== Contact Book Menu =====")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")


def main():
    """Main function that controls the Contact Book program."""

    contacts = {}

    while True:

        display_menu()

        try:
            choice = int(input("Enter your choice (1-5): "))

            if choice == 1:
                add_contact(contacts)

            elif choice == 2:
                view_contacts(contacts)

            elif choice == 3:
                search_contact(contacts)

            elif choice == 4:
                delete_contact(contacts)

            elif choice == 5:
                print("Thank you for using the Contact Book.")
                print("Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number from 1-5.")

        except ValueError:
            print("Invalid input. Please enter a number from 1-5.")

        except Exception as error:
            print(f"An unexpected error occurred: {error}")


# Start the program
if __name__ == "__main__":
    main()