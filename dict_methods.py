# Dictionary Methods

# Setup
scores = {"Alice": 95, "Bob": 82, "Charlie": 91}

# keys, values, items
print(list(scores.keys()))
print(list(scores.values()))
print(list(scores.items()))

print()

# Iterate over keys
for name in scores:
  print(f"{name}: {scores[name]}")

print()

# Iterate with items
for name, score in scores.items():
  print(f"{name} scored {score}")

print()

# Update (merge)
new_scores = {"Diana": 88, "Bob": 90}
scores.update(new_scores)
print(scores)

print()

# Pop with default
removed = scores.pop("Charlie", 0)
print(f"Removed Charlie: {removed}")
print(scores)

print()

# setdefault
scores.setdefault("Eve", 75)
scores.setdefault("Alice", 0)
print(scores)

print()

# Dictionary comprehension
squares = {x: x ** 2 for x in range(6)}
print(squares)

# Filter with comprehension
high = {k: v for k, v in scores.items() if v >= 90}
print(f"High scores: {high}")
