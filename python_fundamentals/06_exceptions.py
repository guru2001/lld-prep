"""
Python Fundamentals - Exception Handling
Covers: try/except, finally, raise, custom exceptions
"""

# Basic Exception Handling
def basic_exception_handling():
    print("=== Basic Exception Handling ===")
    
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("Cannot divide by zero!")
    
    try:
        value = int("not a number")
    except ValueError as e:
        print(f"ValueError occurred: {e}")

# Multiple Exception Handling
def multiple_exceptions():
    print("\n=== Multiple Exceptions ===")
    
    def divide_numbers(a, b):
        try:
            result = a / b
            return result
        except ZeroDivisionError:
            return "Cannot divide by zero"
        except TypeError:
            return "Invalid input types"
        except Exception as e:
            return f"Unexpected error: {e}"
    
    print(divide_numbers(10, 2))
    print(divide_numbers(10, 0))
    print(divide_numbers(10, "2"))

# Else and Finally Clauses
def else_finally_clauses():
    print("\n=== Else and Finally Clauses ===")
    
    def process_file(filename):
        try:
            file = open(filename, 'r')
            content = file.read()
        except FileNotFoundError:
            print(f"File '{filename}' not found")
        except IOError:
            print("Error reading file")
        else:
            print("File read successfully")
            print(f"Content length: {len(content)} characters")
        finally:
            print("Cleanup: Closing file if it was opened")
            # In real code, you'd use context managers for this
    
    process_file("nonexistent.txt")

# Raising Exceptions
def raising_exceptions():
    print("\n=== Raising Exceptions ===")
    
    def check_age(age):
        if age < 0:
            raise ValueError("Age cannot be negative")
        if age > 150:
            raise ValueError("Age seems unrealistic")
        return f"Age {age} is valid"
    
    try:
        print(check_age(25))
        print(check_age(-5))
    except ValueError as e:
        print(f"Error: {e}")

# Custom Exceptions
class InsufficientFundsError(Exception):
    """Custom exception for insufficient funds"""
    pass

class InvalidAmountError(Exception):
    """Custom exception for invalid amount"""
    def __init__(self, amount, message="Invalid amount"):
        self.amount = amount
        self.message = message
        super().__init__(self.message)

def custom_exceptions():
    print("\n=== Custom Exceptions ===")
    
    class BankAccount:
        def __init__(self, balance=0):
            self.balance = balance
        
        def withdraw(self, amount):
            if amount <= 0:
                raise InvalidAmountError(amount, "Amount must be positive")
            if amount > self.balance:
                raise InsufficientFundsError(
                    f"Insufficient funds. Balance: ${self.balance}, Requested: ${amount}"
                )
            self.balance -= amount
            return f"Withdrew ${amount}. New balance: ${self.balance}"
    
    account = BankAccount(1000)
    
    try:
        print(account.withdraw(500))
        print(account.withdraw(600))  # This will raise InsufficientFundsError
    except InsufficientFundsError as e:
        print(f"Bank Error: {e}")
    except InvalidAmountError as e:
        print(f"Invalid Amount Error: {e.amount} - {e.message}")

# Assertions
def assertions():
    print("\n=== Assertions ===")
    
    def calculate_average(numbers):
        assert len(numbers) > 0, "List cannot be empty"
        assert all(isinstance(n, (int, float)) for n in numbers), "All items must be numbers"
        return sum(numbers) / len(numbers)
    
    try:
        print(f"Average: {calculate_average([1, 2, 3, 4, 5])}")
        print(f"Average: {calculate_average([])}")  # This will raise AssertionError
    except AssertionError as e:
        print(f"Assertion failed: {e}")

# Exception Chaining
def exception_chaining():
    print("\n=== Exception Chaining ===")
    
    def process_data(data):
        try:
            result = int(data) * 2
            return result
        except ValueError as e:
            raise TypeError(f"Could not process data: {data}") from e
    
    try:
        process_data("not a number")
    except TypeError as e:
        print(f"TypeError: {e}")
        print(f"Caused by: {e.__cause__}")

# Context Managers (with statement)
def context_managers():
    print("\n=== Context Managers ===")
    
    # Built-in context manager (file handling)
    try:
        with open("example.txt", "w") as f:
            f.write("Hello, World!")
        print("File written successfully")
    except IOError as e:
        print(f"IO Error: {e}")
    
    # Custom context manager
    class Timer:
        def __init__(self, name):
            self.name = name
        
        def __enter__(self):
            print(f"Starting {self.name}")
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            print(f"Ending {self.name}")
            return False  # Don't suppress exceptions
    
    with Timer("operation"):
        print("Performing some operation")

if __name__ == "__main__":
    basic_exception_handling()
    multiple_exceptions()
    else_finally_clauses()
    raising_exceptions()
    custom_exceptions()
    assertions()
    exception_chaining()
    context_managers()

