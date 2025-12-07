"""
Python Fundamentals - Basics
Covers: Variables, Data Types, Type Conversion, Operators
"""

# Variables and Data Types
name = "Python"  # String
age = 30  # Integer
height = 5.9  # Float
is_student = True  # Boolean
nothing = None  # NoneType

# Type checking
print(f"Type of name: {type(name)}")
print(f"Type of age: {type(age)}")
print(f"Type of height: {type(height)}")
print(f"Type of is_student: {type(is_student)}")
print(f"Type of nothing: {type(nothing)}")

# Type conversion
num_str = "123"
num_int = int(num_str)
num_float = float(num_str)
str_from_int = str(num_int)

print(f"\nType conversions:")
print(f"String '123' to int: {num_int}, type: {type(num_int)}")
print(f"String '123' to float: {num_float}, type: {type(num_float)}")
print(f"Int to string: {str_from_int}, type: {type(str_from_int)}")

# Arithmetic Operators
a, b = 10, 3
print(f"\nArithmetic operations with a={a}, b={b}:")
print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

# Comparison Operators
print(f"\nComparison operations:")
print(f"{a} == {b}: {a == b}")
print(f"{a} != {b}: {a != b}")
print(f"{a} > {b}: {a > b}")
print(f"{a} < {b}: {a < b}")
print(f"{a} >= {b}: {a >= b}")
print(f"{a} <= {b}: {a <= b}")

# Logical Operators
x, y = True, False
print(f"\nLogical operations with x={x}, y={y}:")
print(f"x and y: {x and y}")
print(f"x or y: {x or y}")
print(f"not x: {not x}")

# String Operations
str1 = "Hello"
str2 = "World"
print(f"\nString operations:")
print(f"Concatenation: {str1} + ' ' + {str2} = {str1 + ' ' + str2}")
print(f"Repetition: {str1} * 3 = {str1 * 3}")
print(f"Length: len('{str1}') = {len(str1)}")
print(f"Uppercase: '{str1}'.upper() = {str1.upper()}")
print(f"Lowercase: '{str1}'.lower() = {str1.lower()}")
print(f"String formatting (f-string): f'{str1} {str2}' = {f'{str1} {str2}'}")

# Multiple Assignment
a, b, c = 1, 2, 3
print(f"\nMultiple assignment: a={a}, b={b}, c={c}")

# Swapping variables
a, b = b, a
print(f"After swapping: a={a}, b={b}")

