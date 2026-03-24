lst = [1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10]
print(lst)

# indexing and slicing
print(lst[0]) # 1
print(lst[1]) # 2
print(lst[-1]) # 10
print(lst[0:5]) # [1, 2, 3, 4
print(lst[5:]) # [6, 7, 8, 9, 10]


#unpacking
a , b , c , d , *e = lst
print(a) # 1
print(d) # 4
print(e) # [5, 6, 7, 8, 9, 10]

# checking  items 
print(11 in lst) # False
print(5 in lst) # True

# Adding items to a list
lst.append(11)
print(lst) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# Inserting items to a list
lst.insert(0, 0)
print(lst) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

# Removing items from a list
lst.remove(0)
print(lst) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

popped_item = lst.pop()
print(popped_item) # 11
print(lst) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

fruits = ['banana', 'orange', 'mango', 'lemon', 'kiwi', 'lime']
del fruits[0: 2]
print(fruits) # ['mango', 'lemon', 'kiwi', 'lime']

# Extending a list
lst.extend([12, 13, 14])
print(lst) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14]

# counting items in a list
print(lst.count(1)) # 1

# Reversing a list
lst.reverse()

# sorting a list
lst.sort()
print(lst) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14]

