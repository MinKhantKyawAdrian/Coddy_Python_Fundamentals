a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

for i in range(a, b):
    if i % 2 == 0 and i > 5:
        print("First even number greater than 5:", i)
        break

for i in range(a, b):
    if i % 7 == 0:
        print("First number divisible by 7:", i)
        break