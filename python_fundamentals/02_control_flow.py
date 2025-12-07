"""
Python Fundamentals - Control Flow
Covers: if/else, loops (for, while), break, continue, pass
"""

# If-Else Statements
def demonstrate_if_else():
    age = 20
    
    if age >= 18:
        print("You are an adult")
    elif age >= 13:
        print("You are a teenager")
    else:
        print("You are a child")
    
    # Ternary operator
    status = "adult" if age >= 18 else "minor"
    print(f"Status: {status}")

# For Loops
def demonstrate_for_loops():
    print("\n=== For Loops ===")
    
    # Iterating over a list
    fruits = ["apple", "banana", "cherry"]
    print("Iterating over list:")
    for fruit in fruits:
        print(f"  - {fruit}")
    
    # Using enumerate
    print("\nUsing enumerate:")
    for index, fruit in enumerate(fruits):
        print(f"  {index}: {fruit}")
    
    # Using range
    print("\nUsing range:")
    for i in range(5):
        print(f"  {i}")
    
    # Range with start and step
    print("\nRange with start and step:")
    for i in range(2, 10, 2):
        print(f"  {i}")
    
    # Iterating over dictionary
    person = {"name": "Alice", "age": 30, "city": "NYC"}
    print("\nIterating over dictionary:")
    for key, value in person.items():
        print(f"  {key}: {value}")
    
    # Iterating over string
    print("\nIterating over string:")
    for char in "Python":
        print(f"  {char}")

# While Loops
def demonstrate_while_loops():
    print("\n=== While Loops ===")
    
    count = 0
    while count < 5:
        print(f"  Count: {count}")
        count += 1
    
    # While with break
    print("\nWhile with break:")
    num = 0
    while True:
        if num >= 5:
            break
        print(f"  {num}")
        num += 1

# Break and Continue
def demonstrate_break_continue():
    print("\n=== Break and Continue ===")
    
    print("Using break (stops at 5):")
    for i in range(10):
        if i == 5:
            break
        print(f"  {i}")
    
    print("\nUsing continue (skips 5):")
    for i in range(10):
        if i == 5:
            continue
        print(f"  {i}")

# Nested Loops
def demonstrate_nested_loops():
    print("\n=== Nested Loops ===")
    print("Multiplication table (3x3):")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"  {i} x {j} = {i * j}")

# Pass Statement
def demonstrate_pass():
    print("\n=== Pass Statement ===")
    # Pass is used as a placeholder for future code
    if True:
        pass  # Do nothing, but syntactically valid
    
    class EmptyClass:
        pass  # Placeholder for class definition
    
    def empty_function():
        pass  # Placeholder for function definition

# List Comprehensions (advanced control flow)
def demonstrate_list_comprehensions():
    print("\n=== List Comprehensions ===")
    
    # Basic list comprehension
    squares = [x**2 for x in range(5)]
    print(f"Squares: {squares}")
    
    # With condition
    even_squares = [x**2 for x in range(10) if x % 2 == 0]
    print(f"Even squares: {even_squares}")
    
    # Nested list comprehension
    matrix = [[i*j for j in range(3)] for i in range(3)]
    print(f"Matrix: {matrix}")

if __name__ == "__main__":
    demonstrate_if_else()
    demonstrate_for_loops()
    demonstrate_while_loops()
    demonstrate_break_continue()
    demonstrate_nested_loops()
    demonstrate_pass()
    demonstrate_list_comprehensions()

