# Iterating Over Elements

lst = ['penguin', 'elephant', 'koala', 'tiger', 'dolphin', 'giraffe', 'kangaroo', 'zebra', 'lion', 'panda']
print(lst)
new_lst = []
for item in lst:
    if len(item) > 5:
        new_lst.append(item)
print(new_lst)
print()

# The enumerate funtion
lst = [80,4,99,36,34]
new = []
for index, num in enumerate(lst):
    if num < 50 or num % 5 == 0:
        new.append(index)
print(new)
print()

# Iterating Over Strings Part 1
text = "Peter Piper picked a peck of pickled peppers"
count = 0
for char in text:
    if char.lower() == 'p':
        count += 1
print("Number of 'p' and 'P' in text: ", count)
print()

# Iterating Over Strings Part 2
text = "Hello world python"
delimiter = "-"

result = delimiter.join(text.split())
print("Result:", result)
print()

# check the string 
lst = ['cat', 'apple', 'dog', 'elephant', 'ant', 'bird']
print(lst)
new_lst = []
for index, str in enumerate(lst):
    if str.startswith("a") or len(str) > 3:
        new_lst.append(index)
print("Strings of index in lst starts with 'a' or len > 3:", new_lst)
print()

numbers = "1234 5678 9012"
prefix = "CODE-"

split = numbers.split()
print(split)
result =[]
for item in split:
    result.append(prefix + item)

print(result)
print(' '.join(result))
