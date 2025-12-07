"""
Python Fundamentals - Decorators and Generators
Covers: Decorators, Generators, Generator Expressions, Iterators
"""

import time
from functools import wraps

# Basic Decorator
def basic_decorator():
    print("=== Basic Decorator ===")
    
    def my_decorator(func):
        def wrapper():
            print("Something is happening before the function is called.")
            func()
            print("Something is happening after the function is called.")
        return wrapper
    
    @my_decorator
    def say_hello():
        print("Hello!")
    
    say_hello()

# Decorator with Arguments
def decorator_with_args():
    print("\n=== Decorator with Arguments ===")
    
    def repeat(num_times):
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                for _ in range(num_times):
                    result = func(*args, **kwargs)
                return result
            return wrapper
        return decorator
    
    @repeat(num_times=3)
    def greet(name):
        print(f"Hello, {name}!")
    
    greet("Alice")

# Timing Decorator
def timing_decorator():
    print("\n=== Timing Decorator ===")
    
    def timer(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(f"{func.__name__} took {end - start:.4f} seconds")
            return result
        return wrapper
    
    @timer
    def slow_function():
        time.sleep(0.1)
        return "Done"
    
    result = slow_function()
    print(f"Result: {result}")

# Caching Decorator
def caching_decorator():
    print("\n=== Caching Decorator ===")
    
    def cache(func):
        cache_dict = {}
        
        @wraps(func)
        def wrapper(*args):
            if args in cache_dict:
                print(f"Cache hit for {args}")
                return cache_dict[args]
            print(f"Computing for {args}")
            result = func(*args)
            cache_dict[args] = result
            return result
        return wrapper
    
    @cache
    def fibonacci(n):
        if n < 2:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    print(f"fibonacci(5) = {fibonacci(5)}")
    print(f"fibonacci(5) = {fibonacci(5)}")  # Should use cache

# Generators
def basic_generators():
    print("\n=== Basic Generators ===")
    
    def countdown(n):
        """Generator function"""
        while n > 0:
            yield n
            n -= 1
    
    print("Countdown:")
    for num in countdown(5):
        print(num, end=" ")
    print()
    
    # Generator object
    gen = countdown(3)
    print(f"Generator object: {gen}")
    print(f"Next value: {next(gen)}")
    print(f"Next value: {next(gen)}")
    print(f"Next value: {next(gen)}")

# Generator for Fibonacci
def fibonacci_generator():
    print("\n=== Fibonacci Generator ===")
    
    def fibonacci():
        a, b = 0, 1
        while True:
            yield a
            a, b = b, a + b
    
    fib = fibonacci()
    print("First 10 Fibonacci numbers:")
    for _ in range(10):
        print(next(fib), end=" ")
    print()

# Generator Expressions
def generator_expressions():
    print("\n=== Generator Expressions ===")
    
    # List comprehension (creates list in memory)
    squares_list = [x**2 for x in range(5)]
    print(f"List: {squares_list}")
    
    # Generator expression (lazy evaluation)
    squares_gen = (x**2 for x in range(5))
    print(f"Generator: {squares_gen}")
    print(f"Values: {list(squares_gen)}")
    
    # Memory efficient for large datasets
    large_gen = (x**2 for x in range(1000000))
    print(f"Large generator created (memory efficient): {type(large_gen)}")

# Generator Pipeline
def generator_pipeline():
    print("\n=== Generator Pipeline ===")
    
    def numbers():
        for i in range(10):
            yield i
    
    def square(nums):
        for num in nums:
            yield num ** 2
    
    def filter_even(nums):
        for num in nums:
            if num % 2 == 0:
                yield num
    
    # Chain generators
    pipeline = filter_even(square(numbers()))
    print("Pipeline result (even squares):")
    for value in pipeline:
        print(value, end=" ")
    print()

# Iterator Protocol
def iterator_protocol():
    print("\n=== Iterator Protocol ===")
    
    class CountDown:
        """Custom iterator class"""
        
        def __init__(self, start):
            self.current = start
        
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.current <= 0:
                raise StopIteration
            self.current -= 1
            return self.current + 1
    
    print("Custom iterator:")
    for num in CountDown(5):
        print(num, end=" ")
    print()

# Generator with send()
def generator_send():
    print("\n=== Generator with send() ===")
    
    def accumulator():
        total = 0
        while True:
            value = yield total
            if value is None:
                break
            total += value
    
    acc = accumulator()
    next(acc)  # Start the generator
    
    print(f"Send 10: {acc.send(10)}")
    print(f"Send 20: {acc.send(20)}")
    print(f"Send 30: {acc.send(30)}")

# Context Manager with Generator
def generator_context_manager():
    print("\n=== Generator as Context Manager ===")
    
    from contextlib import contextmanager
    
    @contextmanager
    def timer():
        start = time.time()
        try:
            yield
        finally:
            end = time.time()
            print(f"Elapsed time: {end - start:.4f} seconds")
    
    with timer():
        time.sleep(0.1)
        print("Doing some work...")

if __name__ == "__main__":
    basic_decorator()
    decorator_with_args()
    timing_decorator()
    caching_decorator()
    basic_generators()
    fibonacci_generator()
    generator_expressions()
    generator_pipeline()
    iterator_protocol()
    generator_send()
    generator_context_manager()

