"""
Python Fundamentals - Modules and Packages
Covers: Importing modules, creating packages, __init__.py, 
        standard library modules
"""

# Standard Library Modules
import math
import random
import datetime
from collections import Counter, defaultdict, deque
from itertools import combinations, permutations

def standard_library_demo():
    print("=== Standard Library Modules ===")
    
    # Math module
    print(f"Pi: {math.pi}")
    print(f"Square root of 16: {math.sqrt(16)}")
    print(f"Ceil of 4.3: {math.ceil(4.3)}")
    print(f"Floor of 4.7: {math.floor(4.7)}")
    
    # Random module
    print(f"\nRandom number: {random.randint(1, 100)}")
    print(f"Random choice: {random.choice(['apple', 'banana', 'cherry'])}")
    
    # Datetime module
    now = datetime.datetime.now()
    print(f"\nCurrent datetime: {now}")
    print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Collections
    print("\n=== Collections ===")
    counter = Counter(['a', 'b', 'a', 'c', 'b', 'a'])
    print(f"Counter: {counter}")
    
    dd = defaultdict(int)
    dd['a'] += 1
    print(f"Defaultdict: {dd}")
    
    dq = deque([1, 2, 3])
    dq.appendleft(0)
    print(f"Deque: {dq}")
    
    # Itertools
    print("\n=== Itertools ===")
    print(f"Combinations of [1,2,3]: {list(combinations([1,2,3], 2))}")
    print(f"Permutations of [1,2,3]: {list(permutations([1,2,3], 2))}")

# Creating and Using Custom Modules
# This would typically be in a separate file, but shown here for demonstration

def custom_module_demo():
    print("\n=== Custom Module Usage ===")
    print("To create a custom module:")
    print("1. Create a .py file (e.g., mymodule.py)")
    print("2. Define functions/classes in it")
    print("3. Import it: import mymodule")
    print("4. Use it: mymodule.my_function()")

# Package Structure Example
def package_structure_demo():
    print("\n=== Package Structure ===")
    print("""
    mypackage/
        __init__.py          # Makes it a package
        module1.py
        module2.py
        subpackage/
            __init__.py
            module3.py
    
    Usage:
        from mypackage import module1
        from mypackage.subpackage import module3
        import mypackage.module2
    """)

# Import Variations
def import_variations():
    print("\n=== Import Variations ===")
    
    # Different import styles
    print("""
    # Standard import
    import math
    
    # Import with alias
    import math as m
    
    # Import specific items
    from math import sqrt, pi
    
    # Import all (not recommended)
    from math import *
    
    # Import with alias
    from math import sqrt as square_root
    """)

# __name__ and __main__
def name_main_demo():
    print("\n=== __name__ and __main__ ===")
    print(f"Current module __name__: {__name__}")
    print("""
    When a Python file is run directly, __name__ == '__main__'
    When imported, __name__ == 'module_name'
    
    Common pattern:
        if __name__ == '__main__':
            # Code to run when script is executed directly
            main()
    """)

# Module Search Path
def module_search_path():
    print("\n=== Module Search Path ===")
    import sys
    print("Python searches for modules in:")
    for path in sys.path:
        print(f"  {path}")

# Reloading Modules
def reloading_modules():
    print("\n=== Reloading Modules ===")
    print("""
    To reload a module during development:
        import importlib
        import mymodule
        importlib.reload(mymodule)
    
    Note: In Python 3.4+, use importlib.reload()
    """)

# Package Initialization
def package_initialization():
    print("\n=== Package Initialization ===")
    print("""
    __init__.py can:
    1. Make a directory a package
    2. Control what's exported: __all__ = ['module1', 'module2']
    3. Initialize package-level code
    4. Import commonly used items for convenience
    
    Example __init__.py:
        from .module1 import function1
        from .module2 import Class1
        __all__ = ['function1', 'Class1']
    """)

if __name__ == "__main__":
    standard_library_demo()
    custom_module_demo()
    package_structure_demo()
    import_variations()
    name_main_demo()
    module_search_path()
    reloading_modules()
    package_initialization()

