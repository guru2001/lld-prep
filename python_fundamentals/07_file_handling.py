"""
Python Fundamentals - File Handling
Covers: Reading, Writing, Context Managers, JSON, CSV
"""

import json
import csv
import os

# Basic File Operations
def basic_file_operations():
    print("=== Basic File Operations ===")
    
    # Writing to a file
    with open("example.txt", "w") as f:
        f.write("Hello, World!\n")
        f.write("This is a test file.\n")
        f.write("Python file handling is easy!")
    
    print("File written successfully")
    
    # Reading from a file
    with open("example.txt", "r") as f:
        content = f.read()
        print(f"\nFile content:\n{content}")
    
    # Reading line by line
    print("\nReading line by line:")
    with open("example.txt", "r") as f:
        for line_num, line in enumerate(f, 1):
            print(f"Line {line_num}: {line.strip()}")
    
    # Reading all lines at once
    with open("example.txt", "r") as f:
        lines = f.readlines()
        print(f"\nTotal lines: {len(lines)}")

# File Modes
def file_modes():
    print("\n=== File Modes ===")
    
    # Append mode
    with open("example.txt", "a") as f:
        f.write("\nThis line was appended!")
    
    # Read and write mode
    with open("example.txt", "r+") as f:
        content = f.read()
        f.write("\nThis was added in r+ mode")
    
    print("File modified using different modes")

# JSON File Handling
def json_file_handling():
    print("\n=== JSON File Handling ===")
    
    # Writing JSON
    data = {
        "name": "Alice",
        "age": 30,
        "city": "NYC",
        "hobbies": ["reading", "coding", "traveling"]
    }
    
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)
    
    print("JSON file written")
    
    # Reading JSON
    with open("data.json", "r") as f:
        loaded_data = json.load(f)
        print(f"Loaded data: {loaded_data}")
        print(f"Name: {loaded_data['name']}")
        print(f"Hobbies: {loaded_data['hobbies']}")

# CSV File Handling
def csv_file_handling():
    print("\n=== CSV File Handling ===")
    
    # Writing CSV
    data = [
        ["Name", "Age", "City"],
        ["Alice", 30, "NYC"],
        ["Bob", 25, "LA"],
        ["Charlie", 35, "Chicago"]
    ]
    
    with open("people.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)
    
    print("CSV file written")
    
    # Reading CSV
    with open("people.csv", "r") as f:
        reader = csv.reader(f)
        print("\nCSV content:")
        for row in reader:
            print(row)
    
    # Reading CSV as dictionary
    with open("people.csv", "r") as f:
        reader = csv.DictReader(f)
        print("\nCSV as dictionary:")
        for row in reader:
            print(f"{row['Name']} - {row['Age']} - {row['City']}")

# File Path Operations
def file_path_operations():
    print("\n=== File Path Operations ===")
    
    file_path = "example.txt"
    
    # Check if file exists
    if os.path.exists(file_path):
        print(f"File '{file_path}' exists")
        
        # Get file size
        size = os.path.getsize(file_path)
        print(f"File size: {size} bytes")
        
        # Get absolute path
        abs_path = os.path.abspath(file_path)
        print(f"Absolute path: {abs_path}")
        
        # Get directory and filename
        directory = os.path.dirname(abs_path)
        filename = os.path.basename(abs_path)
        print(f"Directory: {directory}")
        print(f"Filename: {filename}")
        
        # Split extension
        name, ext = os.path.splitext(filename)
        print(f"Name: {name}, Extension: {ext}")

# Working with Directories
def directory_operations():
    print("\n=== Directory Operations ===")
    
    # Create directory
    dir_name = "test_dir"
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        print(f"Directory '{dir_name}' created")
    
    # List files in directory
    print("\nFiles in current directory:")
    for item in os.listdir("."):
        if os.path.isfile(item):
            print(f"  File: {item}")
        elif os.path.isdir(item):
            print(f"  Directory: {item}")

# Binary File Handling
def binary_file_handling():
    print("\n=== Binary File Handling ===")
    
    # Writing binary data
    data = b"Hello, this is binary data!"
    with open("binary_file.bin", "wb") as f:
        f.write(data)
    
    print("Binary file written")
    
    # Reading binary data
    with open("binary_file.bin", "rb") as f:
        content = f.read()
        print(f"Binary content: {content}")
        print(f"Decoded: {content.decode('utf-8')}")

# Cleanup
def cleanup():
    """Remove test files created during demonstration"""
    test_files = ["example.txt", "data.json", "people.csv", "binary_file.bin"]
    test_dirs = ["test_dir"]
    
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)
            print(f"Removed {file}")
    
    for dir_name in test_dirs:
        if os.path.exists(dir_name):
            os.rmdir(dir_name)
            print(f"Removed directory {dir_name}")

if __name__ == "__main__":
    basic_file_operations()
    file_modes()
    json_file_handling()
    csv_file_handling()
    file_path_operations()
    directory_operations()
    binary_file_handling()
    
    # Uncomment to cleanup test files
    # cleanup()

