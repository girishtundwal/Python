import mymodule as m 
from mymodule import generate_full_name

from math import *
print(pi)                  # 3.141592653589793, pi constant
print(sqrt(2))             # 1.4142135623730951, square root
print(pow(2, 3))           # 8.0, exponential
print(floor(9.81))         # 9, rounding to the lowest
print(ceil(9.81))          # 10, rounding to the highest
print(m.generate_full_name('John', 'Doe'))
print(generate_full_name('Jane', 'Smith'))
