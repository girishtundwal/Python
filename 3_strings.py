str = ''' My name is Girirsh . 
          I am a software Engineer.
          Currently Working in Jaipur. '''

print(str) # This will print the string as it is with the new lines and spaces.
print(len(str)) # 98

# String Concatenation
first_name = "Girirsh"
last_name = "Tundwal"
full_name = first_name + " " + last_name
print(full_name) # Girirsh Tundwal

# String Formatting
a = 2 
b = 3
# First is string interpolation using f-strings (available in Python 3.6 and later)
print(f'{a} + {b} = {a + b}') # 2 + 3 = 5 
# Second is using the format() method
print('{} + {} = {}'.format(a, b, a + b)) # 2 + 3 = 5


language = "Python"
a , b , c , d , e , f = language
print(b) # y

# indexing in string 
print(language[0]) # P
print(language[-1]) # n
print(language[-2]) # o

# Slicing in string
print(language[0:3]) # Pyt
print(language[3:]) # hon
print(language[:-3]) # Pyt
print (language[::2]) # Pto

# String Methods 
challenge = 'thirty days of python'
print(challenge.capitalize()) # 'Thirty days of python'

print(challenge.count('y')) # 3

print(challenge.endswith('on')) # True

# index of first occurrence of character
print(challenge.find('y')) # 6

# index of last occurrence of character
print(challenge.rfind('y')) # 15

print(challenge.isalnum()) # True
print(challenge.isalnum()) # True
print(challenge.isalnum()) # True

lst = ['thirty', 'days', 'of', 'python']
print(' '.join(lst)) # 'thirty days of python'

# Remove all given characters from the string
print(challenge.strip('thirty')) # ' days of python'

# Replace a substring with another substring
print(challenge.replace('python', 'java')) # 'thirty days of java'

# split the string into a list of substrings based on a delimiter
print(challenge.split()) # ['thirty', 'days', 'of', 'python']





