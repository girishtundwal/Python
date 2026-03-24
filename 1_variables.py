first_name = "Girish"
last_name = "Tundwal"
skills = ['Linux', 'Devops', 'SQL', 'Python']

print(f"{first_name} {last_name} have these skillset: {skills}")
# Girish Tundwal have these skillset: ['Linux', 'Devops', 'SQL', 'Python']

# length of variable 
print(f'Length of First Name is : {len(first_name)}')  #6 
print(f'Length of skills variable is : {len(skills)}') #4

# Declaring multiple variable 
a, b , c , d = 1 , 2 , 3 , 4
print(a , b , c , d)

# input Built In Functions 
age = int(input("What is your age ?"))
print(f'{first_name} is of {age} year old')

# Checking Data Types 

country = 'India'                # str
print(type(first_name))          # str
print(type(10))                  # int
print(type(3.14))                # float
print(type(1 + 1j))              # complex
print(type(True))                # bool
print(type([1, 2, 3, 4]))        # list
print(type({'name':'Girish'}))   # dict
print(type((1,2)))               # tuple
print(type(zip([1,2],[3,4])))    # zip

# Casting : Changing Data Types 
num_int = 10 
num_float = float(num_int)
num_str = str(num_int)

print(type(num_float))
print(type(num_int))

