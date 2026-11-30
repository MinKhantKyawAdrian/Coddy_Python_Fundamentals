# List Slicing Part 1
lst = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']

if len(lst) % 2 == 0:
    lst_mid = lst[len(lst)//2-1:len(lst)//2+1]
else:
    lst_mid = lst[len(lst)//2-1:len(lst)//2+2]
print(lst_mid)

