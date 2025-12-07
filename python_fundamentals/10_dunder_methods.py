"""
Python Fundamentals - Dunder Methods (Magic Methods)
Covers: Special methods (__init__, __str__, __repr__, __len__, 
        __eq__, __lt__, __add__, __getitem__, __setitem__, etc.)

Dunder methods (double underscore methods) are special methods in Python
that allow you to define how objects of your class behave with built-in
operations and functions.
"""

# Basic Dunder Methods
class Person:
    """Class demonstrating basic dunder methods"""
    
    def __init__(self, name, age):
        """
        __init__ - Called when an object is created
        This is the constructor method
        """
        self.name = name
        self.age = age
    
    def __str__(self):
        """
        __str__ - Called by str() and print()
        Should return a human-readable string representation
        """
        return f"{self.name}, {self.age} years old"
    
    def __repr__(self):
        """
        __repr__ - Called by repr() and in interactive interpreter
        Should return an unambiguous string representation
        Ideally, should be valid Python code that recreates the object
        """
        return f"Person('{self.name}', {self.age})"
    
    def __len__(self):
        """
        __len__ - Called by len()
        Should return the length of the object
        """
        return len(self.name)

print("=== Basic Dunder Methods ===")
person = Person("Alice", 30)
print(f"str(): {str(person)}")
print(f"repr(): {repr(person)}")
print(f"len(): {len(person)}")
print(f"Direct print: {person}")  # Uses __str__

# Comparison Dunder Methods
class Student:
    """Class demonstrating comparison dunder methods"""
    
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade
    
    def __eq__(self, other):
        """__eq__ - Called by == operator"""
        if isinstance(other, Student):
            return self.grade == other.grade
        return NotImplemented
    
    def __ne__(self, other):
        """__ne__ - Called by != operator (defaults to not __eq__)"""
        return not self.__eq__(other)
    
    def __lt__(self, other):
        """__lt__ - Called by < operator"""
        if isinstance(other, Student):
            return self.grade < other.grade
        return NotImplemented
    
    def __le__(self, other):
        """__le__ - Called by <= operator"""
        if isinstance(other, Student):
            return self.grade <= other.grade
        return NotImplemented
    
    def __gt__(self, other):
        """__gt__ - Called by > operator"""
        if isinstance(other, Student):
            return self.grade > other.grade
        return NotImplemented
    
    def __ge__(self, other):
        """__ge__ - Called by >= operator"""
        if isinstance(other, Student):
            return self.grade >= other.grade
        return NotImplemented
    
    def __hash__(self):
        """__hash__ - Called by hash() and when used as dict key"""
        return hash((self.name, self.grade))
    
    def __str__(self):
        return f"{self.name} (Grade: {self.grade})"

print("\n=== Comparison Dunder Methods ===")
student1 = Student("Alice", 85)
student2 = Student("Bob", 90)
student3 = Student("Charlie", 85)

print(f"{student1} == {student3}: {student1 == student3}")
print(f"{student1} < {student2}: {student1 < student2}")
print(f"{student1} >= {student2}: {student1 >= student2}")

# Arithmetic Dunder Methods
class Vector:
    """Class demonstrating arithmetic dunder methods"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        """__add__ - Called by + operator"""
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented
    
    def __sub__(self, other):
        """__sub__ - Called by - operator"""
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented
    
    def __mul__(self, other):
        """__mul__ - Called by * operator"""
        if isinstance(other, (int, float)):
            return Vector(self.x * other, self.y * other)
        elif isinstance(other, Vector):
            # Dot product
            return self.x * other.x + self.y * other.y
        return NotImplemented
    
    def __rmul__(self, other):
        """__rmul__ - Called when left operand doesn't support *"""
        return self.__mul__(other)
    
    def __truediv__(self, other):
        """__truediv__ - Called by / operator"""
        if isinstance(other, (int, float)):
            return Vector(self.x / other, self.y / other)
        return NotImplemented
    
    def __floordiv__(self, other):
        """__floordiv__ - Called by // operator"""
        if isinstance(other, (int, float)):
            return Vector(self.x // other, self.y // other)
        return NotImplemented
    
    def __mod__(self, other):
        """__mod__ - Called by % operator"""
        if isinstance(other, (int, float)):
            return Vector(self.x % other, self.y % other)
        return NotImplemented
    
    def __pow__(self, other):
        """__pow__ - Called by ** operator"""
        if isinstance(other, (int, float)):
            return Vector(self.x ** other, self.y ** other)
        return NotImplemented
    
    def __abs__(self):
        """__abs__ - Called by abs()"""
        return (self.x ** 2 + self.y ** 2) ** 0.5
    
    def __neg__(self):
        """__neg__ - Called by - (unary minus)"""
        return Vector(-self.x, -self.y)
    
    def __pos__(self):
        """__pos__ - Called by + (unary plus)"""
        return Vector(+self.x, +self.y)
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

print("\n=== Arithmetic Dunder Methods ===")
v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"{v1} + {v2} = {v1 + v2}")
print(f"{v1} - {v2} = {v1 - v2}")
print(f"{v1} * 2 = {v1 * 2}")
print(f"2 * {v1} = {2 * v1}")  # Uses __rmul__
print(f"{v1} * {v2} (dot product) = {v1 * v2}")
print(f"{v1} / 2 = {v1 / 2}")
print(f"abs({v1}) = {abs(v1)}")
print(f"-{v1} = {-v1}")

# Container Dunder Methods
class ShoppingList:
    """Class demonstrating container dunder methods"""
    
    def __init__(self, items=None):
        self.items = items if items else []
    
    def __getitem__(self, index):
        """__getitem__ - Called by [] for getting items"""
        return self.items[index]
    
    def __setitem__(self, index, value):
        """__setitem__ - Called by [] for setting items"""
        self.items[index] = value
    
    def __delitem__(self, index):
        """__delitem__ - Called by del obj[index]"""
        del self.items[index]
    
    def __contains__(self, item):
        """__contains__ - Called by 'in' operator"""
        return item in self.items
    
    def __len__(self):
        """__len__ - Called by len()"""
        return len(self.items)
    
    def __iter__(self):
        """__iter__ - Called by iter() and for loops"""
        return iter(self.items)
    
    def __reversed__(self):
        """__reversed__ - Called by reversed()"""
        return reversed(self.items)
    
    def append(self, item):
        self.items.append(item)
    
    def __str__(self):
        return str(self.items)

print("\n=== Container Dunder Methods ===")
shopping = ShoppingList(["apple", "banana", "cherry"])
print(f"Shopping list: {shopping}")
print(f"Length: {len(shopping)}")
print(f"First item: {shopping[0]}")
shopping[1] = "orange"
print(f"After setting [1] to 'orange': {shopping}")
print(f"'apple' in list: {'apple' in shopping}")
print(f"Iterating:")
for item in shopping:
    print(f"  - {item}")

# Callable Objects
class Multiplier:
    """Class demonstrating __call__ method"""
    
    def __init__(self, factor):
        self.factor = factor
    
    def __call__(self, number):
        """
        __call__ - Makes the object callable like a function
        Called when you use obj()
        """
        return number * self.factor

print("\n=== Callable Objects (__call__) ===")
double = Multiplier(2)
triple = Multiplier(3)

print(f"double(5) = {double(5)}")
print(f"triple(5) = {triple(5)}")
print(f"Is double callable? {callable(double)}")

# Context Manager Dunder Methods
class FileManager:
    """Class demonstrating context manager dunder methods"""
    
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """
        __enter__ - Called when entering 'with' block
        Returns the object to be used in the 'with' statement
        """
        print(f"Opening {self.filename}")
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        __exit__ - Called when exiting 'with' block
        Handles exceptions if they occur
        Returns True to suppress exceptions, False otherwise
        """
        print(f"Closing {self.filename}")
        if self.file:
            self.file.close()
        return False  # Don't suppress exceptions

print("\n=== Context Manager (__enter__, __exit__) ===")
try:
    with FileManager("test.txt", "w") as f:
        f.write("Hello, World!")
        print("File written")
except Exception as e:
    print(f"Error: {e}")

# Attribute Access Dunder Methods
class AttributeDemo:
    """Class demonstrating attribute access dunder methods"""
    
    def __init__(self):
        self._data = {}
    
    def __getattr__(self, name):
        """
        __getattr__ - Called when attribute is not found
        Only called if attribute doesn't exist
        """
        print(f"__getattr__ called for '{name}'")
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")
    
    def __setattr__(self, name, value):
        """
        __setattr__ - Called when setting any attribute
        Be careful not to create infinite recursion!
        """
        if name == "_data" or name.startswith("__"):
            super().__setattr__(name, value)
        else:
            print(f"__setattr__ called: {name} = {value}")
            self._data[name] = value
    
    def __delattr__(self, name):
        """__delattr__ - Called by del obj.attr"""
        print(f"__delattr__ called for '{name}'")
        if name in self._data:
            del self._data[name]
        else:
            raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")
    
    def __getattribute__(self, name):
        """
        __getattribute__ - Called for ALL attribute access
        More powerful but can be dangerous
        """
        if name.startswith("__"):
            return super().__getattribute__(name)
        print(f"__getattribute__ called for '{name}'")
        return super().__getattribute__(name)

print("\n=== Attribute Access Dunder Methods ===")
obj = AttributeDemo()
obj.name = "Alice"
print(f"obj.name = {obj.name}")
del obj.name

# Boolean Conversion
class TruthyFalsy:
    """Class demonstrating __bool__ method"""
    
    def __init__(self, value):
        self.value = value
    
    def __bool__(self):
        """
        __bool__ - Called by bool() and in boolean contexts
        If not defined, __len__ is used (returns False if len() == 0)
        """
        return bool(self.value)
    
    def __str__(self):
        return str(self.value)

print("\n=== Boolean Conversion (__bool__) ===")
truthy = TruthyFalsy(42)
falsy = TruthyFalsy(0)

print(f"bool({truthy}) = {bool(truthy)}")
print(f"bool({falsy}) = {bool(falsy)}")
print(f"if {truthy}: True")
print(f"if {falsy}: False")

# Formatting
class Formattable:
    """Class demonstrating __format__ method"""
    
    def __init__(self, value):
        self.value = value
    
    def __format__(self, format_spec):
        """
        __format__ - Called by format() and f-strings
        format_spec is the format specification string
        """
        if format_spec == "upper":
            return str(self.value).upper()
        elif format_spec == "lower":
            return str(self.value).lower()
        elif format_spec.startswith("repeat"):
            count = int(format_spec.split(":")[1]) if ":" in format_spec else 2
            return str(self.value) * count
        else:
            return str(self.value)

print("\n=== Formatting (__format__) ===")
obj = Formattable("hello")
print(f"format(obj, 'upper'): {format(obj, 'upper')}")
print(f"format(obj, 'lower'): {format(obj, 'lower')}")
print(f"format(obj, 'repeat:3'): {format(obj, 'repeat:3')}")

# Summary of Common Dunder Methods
print("\n=== Summary of Common Dunder Methods ===")
print("""
Object Creation & Representation:
  __init__      - Constructor
  __new__       - Object creation (before __init__)
  __del__       - Destructor
  __str__       - str() and print()
  __repr__      - repr() and interactive interpreter
  __format__    - format() and f-strings
  __bytes__     - bytes()

Comparison:
  __eq__        - ==
  __ne__        - !=
  __lt__        - <
  __le__        - <=
  __gt__        - >
  __ge__        - >=
  __hash__      - hash() and dict keys

Arithmetic:
  __add__       - +
  __sub__       - -
  __mul__       - *
  __truediv__   - /
  __floordiv__  - //
  __mod__       - %
  __pow__       - **
  __abs__       - abs()
  __neg__       - - (unary)
  __pos__       - + (unary)
  __invert__    - ~
  __and__       - &
  __or__        - |
  __xor__       - ^
  __lshift__    - <<
  __rshift__    - >>

Container:
  __len__       - len()
  __getitem__   - obj[key]
  __setitem__   - obj[key] = value
  __delitem__   - del obj[key]
  __contains__  - in operator
  __iter__      - iter() and for loops
  __next__      - next() in iterators
  __reversed__  - reversed()

Context Managers:
  __enter__     - with statement entry
  __exit__      - with statement exit

Attribute Access:
  __getattr__   - Attribute not found
  __getattribute__ - All attribute access
  __setattr__   - Setting attributes
  __delattr__   - Deleting attributes
  __dir__       - dir()

Callable:
  __call__      - Makes object callable

Other:
  __bool__      - bool() and truthiness
  __int__       - int()
  __float__     - float()
  __complex__   - complex()
  __index__     - Used for indexing/slicing
  __copy__      - copy.copy()
  __deepcopy__  - copy.deepcopy()
""")

