# Basic try-except
try:
    x = 10 / 0
except:
    print("Something went wrong")

# Specific exceptions
try:
    a = int("abc")
except ValueError:
    print("ValueError occurred")
except TypeError:
    print("TypeError occurred")

# Multiple exceptions + else + finally
try:
    num1 = int(input("Enter number 1: "))
    num2 = int(input("Enter number 2: "))
    result = num1 / num2
except ValueError:
    print("Invalid input (ValueError)")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", result)
finally:
    print("Execution completed (always runs)")

# Catch all exceptions
try:
    lst = [1, 2, 3]
    print(lst[5])
except Exception as e:
    print("Error:", e)

# Raising custom exception
def withdraw(balance, amount):
    if amount > balance:
        raise Exception("Insufficient balance")
    return balance - amount

try:
    print(withdraw(1000, 1500))
except Exception as e:
    print(e)