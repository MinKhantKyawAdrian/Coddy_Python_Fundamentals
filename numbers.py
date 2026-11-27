print("Numbers divisible by 4 between 30-80:", end=' ')
for num in range(30, 81):
    if num % 4 == 0:
        print(num, end=", ") 

print()

print("\nFirst 8 odd numbers from 15:", end=" ")
for num in range(15, 31, 2):
    if num % 2 == 1:
        print(num, end=", ") 

print()

print("\nCounting backwards, divisible by 5: ", end='')
for num in range(50, 9, -5):
    print(num, end=", ") 

print()

print("\nProduct of numbers divisible by 3 (1-30):", end= ' ')
product = 1
for num in range(1, 31):
    if num % 3 == 0:
        product *= num
print(product)