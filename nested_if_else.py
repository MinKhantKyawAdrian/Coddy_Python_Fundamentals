age = int(input("Enter age: "))
with_parent = input("Enter True or False: ") == "True"

message = "None"

# Write your nested if-else code here
if age >= 18:
    message = "You can watch any movie"
elif age < 18:
    if with_parent == True:
        message = "You can watch PG-13 movies"
    else:
        message = "You can only watch G-rated movies"

print(message)