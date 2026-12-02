name1 = input()  # Reads "Alice"
name2 = input()  # Reads "Bob"
name3 = input()  # CRASH! No data left -> Raises EOFError

print(f"Hello, {name1}, {name2}, and {name3}!")
