n1 = [1, 2, 3]
n2 = [4, 5, 6]
result = map(lambda x, y: x + y, n1, n2)
print("Addition of both list")
print(list(result))


#2
num = [1, 2, 3, 4, 5]
def sq(n):
    return n * n
squre = list(map(sq, num))
print("Squre of numbers")
print(squre)


list1 = [1, 2, 3, 4]
list2 = ['a', 'b', 'c', 'd']

#1
zipped_list = list(zip(list1, list2))
print("1. Zipped list:", zipped_list)

# 2️
zipped_reverse = list(zip(list1, reversed(list2)))
print("2. Zipped with 2nd list reversed:", zipped_reverse)

#3
zipped_dict = dict(zip(list1, list2))
print("3. Zipped into dictionary:", zipped_dict)


i = 0
for i in range(11):
    if i == 5:
        print(i, "f")
        exit()
    else:
        print(i, "t")
