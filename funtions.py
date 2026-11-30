print("square funtion")
def square_number(n):
    return (n * n)

input_num = int(input("Enter an integer: "))
result = square_number(input_num)

print(f"The square of {input_num} is: {result}")
print()

print("rectangle area function")
def calculate_area(length, width):
    return length * width

length = float(input("Enter a length: "))
width = float(input("Enter a width: "))

print("the area of a rectangle:", calculate_area(length, width))
print()

print("cube funtion")
def cube_number(n):
    return n ** 3

input_num = int(input("Enter an integer: "))
result = cube_number(input_num)
print(f"The cube of {input_num} is: {result}")
print()

print("sigma function")
def sigma(n):
    sum = 0
    for i in range(1, n + 1):
        sum += i
    print("Result:",sum)

num = int(input("Enter an Integer: "))
sigma(num)
print()

print("FizzBuzz funtion")
print("Welcome to FizzBuzz!")

def fizzbuzz(num):
    if num % 3 == 0 and num % 7 == 0:
            print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 7 == 0:
         print("Buzz") 
    elif "3" in str(num):
         print("Almost Fizz")
    else:
        print(num)

num = int(input("Enter an Integer: "))
for i in range(1, num + 1):
     fizzbuzz(i)