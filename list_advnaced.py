print("List Slicing Part 1")
lst = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']

if len(lst) % 2 == 0:
    lst_mid = lst[len(lst)//2-1:len(lst)//2+1]
else:
    lst_mid = lst[len(lst)//2-1:len(lst)//2+2]
print(lst_mid)
print()

print("List Slicing Part 2")
lst = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'brown', 'black', 'white', 'gray', 'violet', 'indigo', 'maroon', 'navy']

slice1 = lst[1::3]
slice2= lst[5::-1]
slice3= lst[len(lst)//2::2]

print(slice1)
print(slice2)
print(slice3)
print()

print("Sequence Operators")
def create_pattern(numbers, repeats):
    
    combine = (numbers + numbers)
    multiple = combine * repeats
    return multiple

print(create_pattern([1, 2, 3], 2))

print("Member ship(in, not in)")
lst1 = ['1', '2', '3', '4', '5']
lst2 = ['2', '4', '6']
new_lst = []

for num in lst1:
    if num not in lst2:
        new_lst.append(num)

print(new_lst)