"""
Python Fundamentals - Data Structures
Covers: Lists, Tuples, Sets, Dictionaries
"""

# Lists
def demonstrate_lists():
    print("=== Lists ===")
    
    # Creating lists
    fruits = ["apple", "banana", "cherry"]
    numbers = [1, 2, 3, 4, 5]
    mixed = [1, "hello", 3.14, True]
    
    # List operations
    print(f"Original list: {fruits}")
    fruits.append("orange")  # Add to end
    print(f"After append: {fruits}")
    
    fruits.insert(1, "mango")  # Insert at index
    print(f"After insert: {fruits}")
    
    fruits.remove("banana")  # Remove by value
    print(f"After remove: {fruits}")
    
    popped = fruits.pop()  # Remove and return last item
    print(f"Popped item: {popped}, List: {fruits}")
    
    # List slicing
    print(f"\nList slicing:")
    print(f"numbers: {numbers}")
    print(f"numbers[1:3]: {numbers[1:3]}")
    print(f"numbers[:3]: {numbers[:3]}")
    print(f"numbers[2:]: {numbers[2:]}")
    print(f"numbers[::-1]: {numbers[::-1]}")  # Reverse
    
    # List methods
    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"\nList methods on {nums}:")
    print(f"Length: {len(nums)}")
    print(f"Count of 1: {nums.count(1)}")
    print(f"Index of 4: {nums.index(4)}")
    nums.sort()
    print(f"After sort: {nums}")
    nums.reverse()
    print(f"After reverse: {nums}")

# Tuples
def demonstrate_tuples():
    print("\n=== Tuples ===")
    
    # Creating tuples
    point = (3, 4)
    colors = ("red", "green", "blue")
    single_item = (42,)  # Note the comma
    
    print(f"Point: {point}")
    print(f"Colors: {colors}")
    print(f"Single item tuple: {single_item}")
    
    # Tuple unpacking
    x, y = point
    print(f"Unpacked: x={x}, y={y}")
    
    # Tuples are immutable
    # point[0] = 5  # This would raise an error
    
    # Tuple operations
    combined = point + colors
    print(f"Combined tuples: {combined}")
    print(f"Point repeated 3 times: {point * 3}")

# Sets
def demonstrate_sets():
    print("\n=== Sets ===")
    
    # Creating sets
    fruits = {"apple", "banana", "cherry"}
    numbers = {1, 2, 3, 4, 5}
    
    print(f"Fruits set: {fruits}")
    
    # Set operations
    fruits.add("orange")
    print(f"After add: {fruits}")
    
    fruits.remove("banana")
    print(f"After remove: {fruits}")
    
    # Set operations (union, intersection, difference)
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    
    print(f"\nSet operations:")
    print(f"set1: {set1}, set2: {set2}")
    print(f"Union: {set1 | set2}")
    print(f"Intersection: {set1 & set2}")
    print(f"Difference: {set1 - set2}")
    print(f"Symmetric difference: {set1 ^ set2}")
    
    # Set comprehension
    squares = {x**2 for x in range(5)}
    print(f"Set comprehension: {squares}")

# Dictionaries
def demonstrate_dictionaries():
    print("\n=== Dictionaries ===")
    
    # Creating dictionaries
    person = {
        "name": "Alice",
        "age": 30,
        "city": "NYC"
    }
    
    # Alternative ways
    person2 = dict(name="Bob", age=25, city="LA")
    
    print(f"Person: {person}")
    
    # Accessing values
    print(f"Name: {person['name']}")
    print(f"Age: {person.get('age')}")
    print(f"Country: {person.get('country', 'USA')}")  # Default value
    
    # Modifying dictionaries
    person["age"] = 31
    person["country"] = "USA"
    print(f"After modifications: {person}")
    
    # Dictionary methods
    print(f"\nDictionary methods:")
    print(f"Keys: {list(person.keys())}")
    print(f"Values: {list(person.values())}")
    print(f"Items: {list(person.items())}")
    
    # Dictionary comprehension
    squares_dict = {x: x**2 for x in range(5)}
    print(f"Dictionary comprehension: {squares_dict}")
    
    # Nested dictionaries
    students = {
        "alice": {"age": 20, "grade": "A"},
        "bob": {"age": 21, "grade": "B"}
    }
    print(f"Nested dictionary: {students}")

# Advanced Operations
def demonstrate_advanced_operations():
    print("\n=== Advanced Operations ===")
    
    # List of dictionaries
    people = [
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": 25},
        {"name": "Charlie", "age": 35}
    ]
    
    # Sorting
    sorted_by_age = sorted(people, key=lambda x: x["age"])
    print(f"Sorted by age: {sorted_by_age}")
    
    # Filtering
    young_people = [p for p in people if p["age"] < 30]
    print(f"Young people: {young_people}")
    
    # Mapping
    names = [p["name"] for p in people]
    print(f"Names: {names}")

if __name__ == "__main__":
    demonstrate_lists()
    demonstrate_tuples()
    demonstrate_sets()
    demonstrate_dictionaries()
    demonstrate_advanced_operations()

