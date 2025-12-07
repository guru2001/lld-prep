"""
Python Fundamentals - Functions
Covers: Function definition, parameters, return values, 
        default arguments, *args, **kwargs, lambda functions
"""

# Basic Functions
def greet(name):
    """Simple function with one parameter"""
    return f"Hello, {name}!"

print(greet("Alice"))

# Functions with multiple parameters
def add(a, b):
    """Function with multiple parameters"""
    return a + b

print(f"Add: {add(3, 5)}")

# Default Arguments
def greet_with_title(name, title="Mr."):
    """Function with default argument"""
    return f"Hello, {title} {name}!"

print(greet_with_title("Smith"))
print(greet_with_title("Smith", "Dr."))

# Keyword Arguments
def create_profile(name, age, city):
    """Function demonstrating keyword arguments"""
    return f"{name}, {age} years old, from {city}"

print(create_profile(age=30, city="NYC", name="Alice"))

# *args (Variable positional arguments)
def sum_all(*args):
    """Function that accepts any number of arguments"""
    total = 0
    for num in args:
        total += num
    return total

print(f"Sum of 1,2,3,4,5: {sum_all(1, 2, 3, 4, 5)}")
print(f"Sum of 10,20: {sum_all(10, 20)}")

# **kwargs (Variable keyword arguments)
def print_info(**kwargs):
    """Function that accepts any number of keyword arguments"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("\nPrinting info:")
print_info(name="Alice", age=30, city="NYC")

# Combining *args and **kwargs
def flexible_function(*args, **kwargs):
    """Function that accepts both args and kwargs"""
    print(f"Positional arguments: {args}")
    print(f"Keyword arguments: {kwargs}")

flexible_function(1, 2, 3, name="Alice", age=30)

# Return Multiple Values
def get_name_and_age():
    """Function returning multiple values (as tuple)"""
    return "Alice", 30

name, age = get_name_and_age()
print(f"\nUnpacked return: name={name}, age={age}")

# Lambda Functions (Anonymous functions)
square = lambda x: x ** 2
print(f"\nLambda function - square of 5: {square(5)}")

# Using lambda with built-in functions
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Squared numbers: {squared}")

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {even_numbers}")

# Higher-order functions
def apply_operation(func, value):
    """Function that takes another function as argument"""
    return func(value)

result = apply_operation(lambda x: x * 2, 5)
print(f"Apply operation: {result}")

# Nested Functions
def outer_function(x):
    """Function containing another function"""
    def inner_function(y):
        return y * 2
    
    return inner_function(x) + 10

print(f"Nested function result: {outer_function(5)}")

# Closures
def multiplier(factor):
    """Function that returns a closure"""
    def multiply(number):
        return number * factor
    return multiply

double = multiplier(2)
triple = multiplier(3)

print(f"Double of 5: {double(5)}")
print(f"Triple of 5: {triple(5)}")

# Recursive Functions
def factorial(n):
    """Recursive function to calculate factorial"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")

# Function Annotations (Type Hints)
def calculate_area(length: float, width: float) -> float:
    """Function with type annotations"""
    return length * width

area = calculate_area(5.0, 3.0)
print(f"Area: {area}")

# Docstrings
def documented_function(param1, param2):
    """
    This is a well-documented function.
    
    Args:
        param1: First parameter description
        param2: Second parameter description
    
    Returns:
        Description of return value
    """
    return param1 + param2

