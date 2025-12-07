# ============================================================================
# SINGLETON PATTERN
# ============================================================================
# Ensures a class has only one instance and provides a global point of access
# ============================================================================

from abc import ABC, abstractmethod
from dataclasses import dataclass


class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Singleton, cls).__new__(cls)
            cls._instance.value = None
        return cls._instance
    
    def set_value(self, value):
        self.value = value
    
    def get_value(self):
        return self.value


# Usage of Singleton
print("=== SINGLETON PATTERN ===")
singleton1 = Singleton()
singleton1.set_value("First Instance")
print(f"Singleton1 value: {singleton1.get_value()}")

singleton2 = Singleton()
singleton2.set_value("Second Instance")
print(f"Singleton2 value: {singleton2.get_value()}")
print(f"Singleton1 value after singleton2: {singleton1.get_value()}")
print(f"Are they the same instance? {singleton1 is singleton2}")
print()


# ============================================================================
# SIMPLE FACTORY PATTERN (also called Static Factory)
# ============================================================================
# Provides an interface for creating objects without specifying their exact classes
# Uses a single factory class with a method that creates objects based on parameters
# ============================================================================

class Shape:
    def draw(self):
        pass

class Circle(Shape):
    def draw(self):
        print("Drawing a Circle")

class Square(Shape):
    def draw(self):
        print("Drawing a Square")

class Rectangle(Shape):
    def draw(self):
        print("Drawing a Rectangle")


class ShapeFactory:
    def create_shape(self, shape_type):
        if shape_type.lower() == "circle":
            return Circle()
        elif shape_type.lower() == "square":
            return Square()
        elif shape_type.lower() == "rectangle":
            return Rectangle()
        else:
            raise ValueError(f"Unknown shape type: {shape_type}")


# Usage of Factory Pattern
print("=== FACTORY PATTERN ===")
factory = ShapeFactory()
circle = factory.create_shape("circle")
square = factory.create_shape("square")
rectangle = factory.create_shape("rectangle")

circle.draw()
square.draw()
rectangle.draw()
print()


# ============================================================================
# FACTORY METHOD PATTERN
# ============================================================================
# Defines an interface for creating an object, but lets subclasses decide which
# class to instantiate. Factory Method lets a class defer instantiation to subclasses.
#
# KEY DIFFERENCES FROM ABSTRACT FACTORY:
# 1. Factory Method: Creates ONE product type (e.g., just Documents)
# 2. Abstract Factory: Creates FAMILIES of related products (e.g., Buttons + Checkboxes)
# 3. Factory Method: Uses inheritance (subclasses override factory method)
# 4. Abstract Factory: Uses composition (factory object passed to client)
# 5. Factory Method: One method per factory class
# 6. Abstract Factory: Multiple methods per factory class (one per product type)
# ============================================================================

class Document(ABC):
    @abstractmethod
    def open(self):
        pass
    
    @abstractmethod
    def save(self):
        pass


class PDFDocument(Document):
    def open(self):
        print("Opening PDF document")
    
    def save(self):
        print("Saving PDF document")


class WordDocument(Document):
    def open(self):
        print("Opening Word document")
    
    def save(self):
        print("Saving Word document")


# Abstract Creator with Factory Method
class DocumentCreator(ABC):
    # This is the Factory Method - subclasses will override it
    @abstractmethod
    def create_document(self) -> Document:
        pass
    
    # Template method that uses the factory method
    def new_document(self):
        doc = self.create_document()  # Factory method call
        doc.open()
        return doc


# Concrete Creators - each creates a specific type of document
class PDFCreator(DocumentCreator):
    def create_document(self) -> Document:
        return PDFDocument()


class WordCreator(DocumentCreator):
    def create_document(self) -> Document:
        return WordDocument()


# Usage of Factory Method Pattern
print("=== FACTORY METHOD PATTERN ===")
pdf_creator = PDFCreator()
pdf_doc = pdf_creator.new_document()

word_creator = WordCreator()
word_doc = word_creator.new_document()
print()


# ============================================================================
# ABSTRACT FACTORY PATTERN
# ============================================================================
# Provides an interface for creating families of related or dependent objects
# without specifying their concrete classes
#
# KEY DIFFERENCES FROM FACTORY METHOD:
# 1. Abstract Factory: Creates MULTIPLE related products (families)
# 2. Factory Method: Creates ONE product type
# 3. Abstract Factory: Client receives a factory object (composition)
# 4. Factory Method: Client uses inheritance (subclass overrides method)
# 5. Abstract Factory: Factory has multiple creation methods (one per product)
# 6. Factory Method: Factory has one creation method
#
# EXAMPLE: Abstract Factory creates Button + Checkbox (family of UI components)
#          Factory Method creates just Document (single product type)
# ============================================================================

# Abstract Products
class Button(ABC):
    @abstractmethod
    def render(self):
        pass

class Checkbox(ABC):
    @abstractmethod
    def render(self):
        pass


# Concrete Products for Windows
class WindowsButton(Button):
    def render(self):
        print("Rendering a Windows button")

class WindowsCheckbox(Checkbox):
    def render(self):
        print("Rendering a Windows checkbox")


# Concrete Products for Mac
class MacButton(Button):
    def render(self):
        print("Rendering a Mac button")

class MacCheckbox(Checkbox):
    def render(self):
        print("Rendering a Mac checkbox")


# Abstract Factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass
    
    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass


# Concrete Factories
class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()
    
    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()


class MacFactory(GUIFactory):
    def create_button(self) -> Button:
        return MacButton()
    
    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()


# Client code
def create_ui(factory: GUIFactory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()
    button.render()
    checkbox.render()


# Usage of Abstract Factory Pattern
print("=== ABSTRACT FACTORY PATTERN ===")
print("Creating Windows UI:")
windows_factory = WindowsFactory()
create_ui(windows_factory)

print("\nCreating Mac UI:")
mac_factory = MacFactory()
create_ui(mac_factory)


# ============================================================================
# REPOSITORY PATTERN
# ============================================================================
# Encapsulates data-access logic, letting the domain layer stay persistence-agnostic
# ============================================================================


@dataclass
class User:
    user_id: int
    name: str
    active: bool = True


class UserRepository(ABC):
    @abstractmethod
    def add(self, user: User) -> None:
        pass

    @abstractmethod
    def get_by_id(self, user_id: int) -> User | None:
        pass

    @abstractmethod
    def list_active(self) -> list[User]:
        pass

    @abstractmethod
    def deactivate(self, user_id: int) -> None:
        pass


class InMemoryUserRepository(UserRepository):
    def __init__(self):
        self._users: dict[int, User] = {}

    def add(self, user: User) -> None:
        self._users[user.user_id] = user

    def get_by_id(self, user_id: int) -> User | None:
        return self._users.get(user_id)

    def list_active(self) -> list[User]:
        return [user for user in self._users.values() if user.active]

    def deactivate(self, user_id: int) -> None:
        if user := self._users.get(user_id):
            user.active = False


# Usage of Repository Pattern
print("\n=== REPOSITORY PATTERN ===")
repository = InMemoryUserRepository()
repository.add(User(1, "Alice"))
repository.add(User(2, "Bob"))
repository.add(User(3, "Charlie"))

print("All active users before deactivation:")
for user in repository.list_active():
    print(f"{user.user_id}: {user.name}")

bob = repository.get_by_id(2)
print(f"\nFetched user 2 -> {bob}")

repository.deactivate(2)
print("\nAll active users after deactivation:")
for user in repository.list_active():
    print(f"{user.user_id}: {user.name}")
print()


# ============================================================================
# BUILDER PATTERN
# ============================================================================
# Separates the construction of a complex object from its representation,
# allowing the same construction process to create different representations.
# Useful when an object has many optional parameters or requires step-by-step construction.
# ============================================================================

class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None
        self.gpu = None
        self.motherboard = None
    
    def __str__(self):
        parts = []
        if self.cpu:
            parts.append(f"CPU: {self.cpu}")
        if self.ram:
            parts.append(f"RAM: {self.ram}")
        if self.storage:
            parts.append(f"Storage: {self.storage}")
        if self.gpu:
            parts.append(f"GPU: {self.gpu}")
        if self.motherboard:
            parts.append(f"Motherboard: {self.motherboard}")
        return ", ".join(parts) if parts else "Empty computer"


class ComputerBuilder:
    def __init__(self):
        self.computer = Computer()
    
    def set_cpu(self, cpu: str):
        self.computer.cpu = cpu
        return self  # Fluent interface for method chaining
    
    def set_ram(self, ram: str):
        self.computer.ram = ram
        return self
    
    def set_storage(self, storage: str):
        self.computer.storage = storage
        return self
    
    def set_gpu(self, gpu: str):
        self.computer.gpu = gpu
        return self
    
    def set_motherboard(self, motherboard: str):
        self.computer.motherboard = motherboard
        return self
    
    def build(self):
        return self.computer


# Director (optional) - provides predefined configurations
class GamingComputerDirector:
    @staticmethod
    def build_gaming_pc(builder: ComputerBuilder):
        return (builder
                .set_cpu("Intel i9-13900K")
                .set_ram("32GB DDR5")
                .set_storage("1TB NVMe SSD")
                .set_gpu("NVIDIA RTX 4090")
                .set_motherboard("ASUS ROG Z790")
                .build())


class OfficeComputerDirector:
    @staticmethod
    def build_office_pc(builder: ComputerBuilder):
        return (builder
                .set_cpu("Intel i5-12400")
                .set_ram("16GB DDR4")
                .set_storage("512GB SSD")
                .set_motherboard("ASUS B660")
                .build())


# Usage of Builder Pattern
print("=== BUILDER PATTERN ===")
builder = ComputerBuilder()

# Custom build
custom_pc = (builder
            .set_cpu("AMD Ryzen 7 5800X")
            .set_ram("16GB DDR4")
            .set_storage("1TB SSD")
            .set_gpu("NVIDIA RTX 3070")
            .build())
print(f"Custom PC: {custom_pc}")

# Using Director for predefined configurations
gaming_builder = ComputerBuilder()
gaming_pc = GamingComputerDirector.build_gaming_pc(gaming_builder)
print(f"Gaming PC: {gaming_pc}")

office_builder = ComputerBuilder()
office_pc = OfficeComputerDirector.build_office_pc(office_builder)
print(f"Office PC: {office_pc}")
print()


# ============================================================================
# PROTOTYPE PATTERN
# ============================================================================
# Creates objects by cloning existing instances (prototypes) rather than
# creating new instances from scratch. Useful when object creation is expensive
# or when you need to create objects that are similar to existing ones.
# ============================================================================

import copy

class ShapePrototype(ABC):
    @abstractmethod
    def clone(self):
        pass
    
    @abstractmethod
    def draw(self):
        pass


@dataclass
class Circle(ShapePrototype):
    radius: float
    color: str
    x: int = 0
    y: int = 0
    
    def clone(self):
        # Deep copy to ensure independent objects
        return copy.deepcopy(self)
    
    def draw(self):
        print(f"Drawing Circle: radius={self.radius}, color={self.color}, "
              f"position=({self.x}, {self.y})")


@dataclass
class Rectangle(ShapePrototype):
    width: float
    height: float
    color: str
    x: int = 0
    y: int = 0
    
    def clone(self):
        return copy.deepcopy(self)
    
    def draw(self):
        print(f"Drawing Rectangle: {self.width}x{self.height}, color={self.color}, "
              f"position=({self.x}, {self.y})")


# Prototype Manager - stores and manages prototypes
class ShapePrototypeManager:
    def __init__(self):
        self._prototypes: dict[str, ShapePrototype] = {}
    
    def register_prototype(self, name: str, prototype: ShapePrototype):
        self._prototypes[name] = prototype
    
    def get_prototype(self, name: str) -> ShapePrototype | None:
        prototype = self._prototypes.get(name)
        return prototype.clone() if prototype else None


# Usage of Prototype Pattern
print("=== PROTOTYPE PATTERN ===")

# Create initial prototypes
red_circle = Circle(radius=10.0, color="red", x=0, y=0)
blue_rectangle = Rectangle(width=20.0, height=15.0, color="blue", x=0, y=0)

# Register prototypes
manager = ShapePrototypeManager()
manager.register_prototype("red_circle", red_circle)
manager.register_prototype("blue_rectangle", blue_rectangle)

# Clone prototypes to create new instances
circle1 = manager.get_prototype("red_circle")
circle2 = manager.get_prototype("red_circle")

# Modify cloned instances independently
if circle1:
    circle1.x = 10
    circle1.y = 20
    circle1.draw()

if circle2:
    circle2.x = 30
    circle2.y = 40
    circle2.draw()

# Verify they are different objects
print(f"Are circle1 and circle2 the same object? {circle1 is circle2}")
print(f"Original red_circle position: ({red_circle.x}, {red_circle.y})")

# Clone rectangle
rect1 = manager.get_prototype("blue_rectangle")
if rect1:
    rect1.x = 50
    rect1.y = 60
    rect1.draw()

print()
