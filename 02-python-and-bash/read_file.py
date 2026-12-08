"""
Task 4: Read from a File
Opens the file created by write_file.py in read mode and
displays its content using file.read().
"""

filename = "notes.txt"

try:
    with open(filename, "r") as file:  # 'r' = read mode
        content = file.read()
    print(f"--- Contents of {filename} ---")
    print(content)
    print("----------------------------")
except FileNotFoundError:
    print(f"Error: '{filename}' not found. Run write_file.py first.")
