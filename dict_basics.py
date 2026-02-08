# Dictionary Basics

# Create a dictionary
person = {"name": "Alice", "age": 25, "city": "New York"}
print(person)

print()

# Access by key
print(person["name"])
print(person["age"])

print()

# Safe access with get
print(person.get("email"))
print(person.get("email", "N/A"))

print()

# Modify values
person["age"] = 26
print(person)

# Add new key
person["email"] = "alice@example.com"
print(person)

# Delete a key
del person["city"]
print(person)

print()

# Length and membership
print(f"Keys: {len(person)}")
print("name" in person)
print("city" in person)

print()

# Create from dict()
colors = dict(red=1, green=2, blue=3)
print(colors)
