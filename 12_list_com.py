# List Comprehension
# [expression for i in iterable if condition]

lst =[(i , i**2) for i in range(1 , 11) if i%2 == 0]
print(lst) 

# Flattening a two dimensional array
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [ number for row in list_of_lists for number in row]
print(flattened_list) # [1, 2, 3, 4, 5, 6, 7, 8, 9 ]

# Lambda Functions
square = lambda x : x**2
print(square(5)) # 25

# Lambda Functions with another function
def power(x):
    return lambda n : x ** n

cube = power(2)(3)   # function power now need 2 arguments to run, in separate rounded brackets
print(cube)          # 8
two_power_of_five = power(2)(5) 
print(two_power_of_five)  # 32

# Practice Exercise
lst = [(i , 1 , i , i**2 , i**3 , i**4 , i**5) for i in range(11)]
print(lst)


countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
lst =[[country.upper() ,country[0:3].upper() , city.upper()] for row in countries for country, city in row]
print(lst)

lst  = [{'country': country.upper() , 'city': city.upper()} for row in countries for country, city in row]
print(lst)
