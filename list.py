print("list methods")
lst1 = [9, 8, 7, 6, 5]
lst2 = [4, 3, 2, 1]

def merge(lst1, lst2):
    merge = []
    for element in lst1:
        merge.append(element)
    print(merge)
    for element in lst2:
        merge.append(element)
    print(merge)
    merge.sort()
    print(merge)

merge(lst1, lst2)
print()

print("Product list")
lst = [1, 2, 3]

def prod(lst):
    prod = 1
    for element in lst:
        prod *= element
    print("Product of all elements in the lst:", prod)

prod(lst)
print()

print("Reverse list")
lst = [1, 2, 3]

def reverse(lst):
    res_lst = []
    for i in range(len(lst)):
        res_lst.append(lst[len(lst) - i - 1])
    print("Reverse list:", res_lst)

reverse(lst)
print()

print("sum_elements funtion")
lst = [1, 2, 3, 4, 5]

def sum_elements(lst):
    total = 0
    for i in range(len(lst)):
        total += lst[i]
    print("Sum of all elements in the lst:", total)

sum_elements(lst)
print()

print("combine and filter funtion")
lst = [1, 5, 3, 8, 2, 7, 4, 6]
threshold = 4

def combine_and_filter(lst, threshold):
    filtered = []
    for i in range(len(lst)):
        if lst[i] > threshold:
            filtered.append(lst[i])
    filtered.sort()
    return filtered

print(combine_and_filter(lst, threshold))
print()
