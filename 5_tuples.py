fruits = ('banana', 'orange', 'mango', 'lemon')
first_fruit = fruits[0]
last_fruit = fruits[-1]

# Slicing tuples
all_fruits = fruits[0:4]
some_fruits = fruits[1:3]
middle_two_items = tpl[-3:-1]  # does not include item at index 3 (-1)


# Changing tuple to list
fruits_list = list(fruits)
fruits_list[0] = 'avocado'
fruits = tuple(fruits_list)

# Unpacking tuples
fruits = ('banana', 'orange', 'mango')
first, second, third = fruits

print(first)  # Output: banana
print(second)  # Output: orange
print(third)  # Output: mango

fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables


fruits = ('banana', 'orange', 'mango', 'lemon')
del fruits
