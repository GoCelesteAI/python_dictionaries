# Contact Book

# Empty dictionary for contacts
contacts = {}

print("Contact Book")
print("Commands: add, search, list, delete, quit")

# Main loop
while True:
  cmd = input("\nCommand: ")

  # Add a contact
  if cmd == "add":
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    contacts[name] = {"phone": phone, "email": email}
    print(f"Added {name}")

  # Search for a contact
  elif cmd == "search":
    name = input("Search name: ")
    if name in contacts:
      info = contacts[name]
      print(f"  Phone: {info['phone']}")
      print(f"  Email: {info['email']}")
    else:
      print(f"{name} not found!")

  # List all contacts
  elif cmd == "list":
    if len(contacts) == 0:
      print("No contacts!")
    else:
      print(f"\nContacts ({len(contacts)}):")
      for name, info in contacts.items():
        print(f"  {name}: {info['phone']}, {info['email']}")

  # Delete a contact
  elif cmd == "delete":
    name = input("Delete name: ")
    if name in contacts:
      del contacts[name]
      print(f"Deleted {name}")
    else:
      print(f"{name} not found!")

  # Quit
  elif cmd == "quit":
    print(f"Total contacts: {len(contacts)}")
    break

  else:
    print("Unknown command!")
