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
print()

list = ['1', '2', '3', '4', '5']
list1 = ['1', '2', '3', '4']

if len(list) >= 5:
    print((list[:2] + list[-2:]))
elif len(list) < 5:
    print([list[0], list[-1]])

if len(list1) >= 5:
    print((list1[:2] + list1[-2:]))
elif len(list1) < 5:
    print([list1[0], list1[-1]])
print()

original_list = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15']
list1 = original_list[2::4]
list2 = original_list[2:-2]
list3 = original_list[::-2]
list4 = original_list[:3] + original_list[-3:]


print("List 1:", list1)
print("List 2:", list2)
print("List 3:", list3)
print("List 4:", list4)
print()

numbers = ['1', '2', '3']

reversed_numbers = numbers[::-1]
step1 = numbers + reversed_numbers
step2 = [numbers[0]] + step1 + [numbers[-1]]
step3 = step2 * 2
print(step3)
print()

print("Not mutual friend funtion")
list1 = ["John", "Emma", "Mike", "Sarah"]
list2 = ["Emma", "Tom", "Sarah", "Peter"]

list3= []

def not_mutual_friends(list1, list2):
    for friend in list1:
        if friend not in list2:
            list3.append(friend)
    for friend in list2:
        if friend not in list1:
            list3.append(friend)

    print(list3)
         
not_mutual_friends(list1, list2)