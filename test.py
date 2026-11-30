#List Slicing Part 2
lst = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'pink', 'brown', 'black', 'white', 'gray', 'violet', 'indigo', 'maroon', 'navy']

slice1 = lst[1::3]
slice2= lst[5::-1]
slice3= lst[len(lst)//2::2]

print(slice1)
print(slice2)
print(slice3)
