"""
Python Fundamentals - Object-Oriented Programming
Covers: Classes, Objects, Inheritance, Polymorphism, Encapsulation
"""

# Basic Class
class Dog:
    """Simple class example"""
    
    # Class variable (shared by all instances)
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        """Constructor method"""
        self.name = name  # Instance variable
        self.age = age
    
    def bark(self):
        """Instance method"""
        return f"{self.name} says Woof!"
    
    def get_info(self):
        """Another instance method"""
        return f"{self.name} is {self.age} years old"

# Creating objects
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print("=== Basic Class ===")
print(dog1.bark())
print(dog2.get_info())
print(f"Species: {Dog.species}")

# Inheritance
class Animal:
    """Base class"""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        return "Some generic sound"
    
    def get_info(self):
        return f"{self.name} is {self.age} years old"

class Cat(Animal):
    """Derived class inheriting from Animal"""
    
    def speak(self):
        """Method overriding"""
        return f"{self.name} says Meow!"

class Bird(Animal):
    """Another derived class"""
    
    def __init__(self, name, age, can_fly=True):
        """Extending constructor"""
        super().__init__(name, age)  # Call parent constructor
        self.can_fly = can_fly
    
    def speak(self):
        return f"{self.name} says Tweet!"

print("\n=== Inheritance ===")
cat = Cat("Whiskers", 2)
bird = Bird("Tweety", 1, True)

print(cat.speak())
print(bird.speak())
print(bird.get_info())

# Encapsulation (Private attributes)
class BankAccount:
    """Class demonstrating encapsulation"""
    
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self._balance = balance  # Protected (convention)
        self.__pin = "1234"  # Private (name mangling)
    
    def deposit(self, amount):
        """Public method"""
        if amount > 0:
            self._balance += amount
            return f"Deposited ${amount}. New balance: ${self._balance}"
        return "Invalid amount"
    
    def withdraw(self, amount):
        """Public method"""
        if 0 < amount <= self._balance:
            self._balance -= amount
            return f"Withdrew ${amount}. New balance: ${self._balance}"
        return "Insufficient funds"
    
    def get_balance(self):
        """Public method to access balance"""
        return self._balance
    
    def _validate_pin(self, pin):
        """Protected method"""
        return pin == self.__pin

print("\n=== Encapsulation ===")
account = BankAccount("12345", 1000)
print(account.deposit(500))
print(account.withdraw(200))
print(f"Balance: ${account.get_balance()}")

# Polymorphism
class Shape:
    """Base class for shapes"""
    
    def area(self):
        raise NotImplementedError("Subclass must implement area()")
    
    def perimeter(self):
        raise NotImplementedError("Subclass must implement perimeter()")

class Rectangle(Shape):
    """Rectangle class"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    """Circle class"""
    
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

print("\n=== Polymorphism ===")
shapes = [Rectangle(5, 3), Circle(4), Rectangle(2, 2)]

for shape in shapes:
    print(f"{type(shape).__name__} - Area: {shape.area():.2f}, Perimeter: {shape.perimeter():.2f}")

# Class Methods and Static Methods
class MathUtils:
    """Class demonstrating class and static methods"""
    
    pi = 3.14159
    
    def __init__(self, value):
        self.value = value
    
    @classmethod
    def from_string(cls, string_value):
        """Class method - alternative constructor"""
        return cls(float(string_value))
    
    @staticmethod
    def add(a, b):
        """Static method - doesn't need class or instance"""
        return a + b
    
    @classmethod
    def get_pi(cls):
        """Class method accessing class variable"""
        return cls.pi

print("\n=== Class and Static Methods ===")
obj1 = MathUtils(10)
obj2 = MathUtils.from_string("20")
print(f"Object 1 value: {obj1.value}")
print(f"Object 2 value: {obj2.value}")
print(f"Static method add: {MathUtils.add(5, 3)}")
print(f"Class method get_pi: {MathUtils.get_pi()}")

# Property Decorators
class Temperature:
    """Class demonstrating property decorators"""
    
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Getter for celsius"""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """Setter for celsius"""
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """Computed property"""
        return self._celsius * 9/5 + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """Setter for fahrenheit"""
        self._celsius = (value - 32) * 5/9

print("\n=== Property Decorators ===")
temp = Temperature(25)
print(f"Celsius: {temp.celsius}°C")
print(f"Fahrenheit: {temp.fahrenheit}°F")
temp.fahrenheit = 100
print(f"After setting to 100°F, Celsius: {temp.celsius}°C")

# Special Methods (Magic Methods)
class Book:
    """Class demonstrating special methods"""
    
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        """String representation"""
        return f"'{self.title}' by {self.author}"
    
    def __repr__(self):
        """Developer representation"""
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __len__(self):
        """Length of book"""
        return self.pages
    
    def __eq__(self, other):
        """Equality comparison"""
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False
    
    def __lt__(self, other):
        """Less than comparison"""
        if isinstance(other, Book):
            return self.pages < other.pages
        return NotImplemented

print("\n=== Special Methods ===")
book1 = Book("1984", "George Orwell", 328)
book2 = Book("Animal Farm", "George Orwell", 112)

print(f"String representation: {book1}")
print(f"Length: {len(book1)} pages")
print(f"book1 < book2: {book1 < book2}")

