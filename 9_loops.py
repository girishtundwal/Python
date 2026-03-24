# ================================
# WHAT IS LOOP?
# ================================
# Loop is used to execute a block of code repeatedly

# Types:
# 1. while loop
# 2. for loop


# ================================
# WHILE LOOP
# ================================
# Runs until condition becomes False

count = 0
while count < 5:
    print(count)
    count += 1
# Output: 0 1 2 3 4


count = 0
while count < 5:
    print(count)
    count += 1
else:
    print(count)
# Output ends with 5



count = 0
while count < 5:
    print(count)
    count += 1
    if count == 3:
        break
# Output: 0 1 2


# CONTINUE (SKIP ITERATION)
count = 0
while count < 5:
    count += 1
    if count == 3:
        continue
    print(count)
# Output: 1 2 4 5


# ================================
# FOR LOOP
# ================================
# Used to iterate over sequence

numbers = [0, 1, 2, 3, 4, 5]

for number in numbers:
    print(number)


# ================================
# LOOP THROUGH STRING
# ================================
language = 'Python'

for letter in language:
    print(letter)


# ================================
# FOR LOOP WITH BREAK
# ================================
numbers = [0, 1, 2, 3, 4, 5]

for number in numbers:
    if number == 3:
        break
    print(number)
# Output: 0 1 2


# ================================
# FOR LOOP WITH CONTINUE
# ================================
numbers = [0, 1, 2, 3, 4, 5]

for number in numbers:
    if number == 3:
        continue
    print(number)
# Output: 0 1 2 4 5


# ================================
# RANGE FUNCTION
# ================================
# range(start, stop, step)

for i in range(6):
    print(i)
# 0 to 5

for i in range(1, 6):
    print(i)
# 1 to 5

for i in range(0, 11, 2):
    print(i)
# even numbers


# ================================
# NESTED LOOPS
# ================================
for i in range(3):
    for j in range(3):
        print(i, j)


# ================================
# FOR ELSE
# ================================
for number in range(6):
    print(number)
else:
    print('Loop finished')


# ================================
# PASS (DO NOTHING)
# ================================
for number in range(6):
    pass
# used as placeholder


# ================================
# PRACTICAL EXAMPLES
# ================================

# Print numbers 0–10
for i in range(11):
    print(i)

# Print even numbers
for i in range(0, 11, 2):
    print(i)

# Print odd numbers
for i in range(1, 11, 2):
    print(i)

# Sum of numbers
total = 0
for i in range(11):
    total += i
print(total)

# Multiplication table
for i in range(1, 6):
    print(f"{i} x {i} = {i*i}")

# Reverse loop
for i in range(10, 0, -1):
    print(i)

