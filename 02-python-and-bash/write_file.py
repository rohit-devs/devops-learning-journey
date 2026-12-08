"""
Task 3: Write to a File
Creates (or overwrites) a text file and writes content to it
using open() and write().
"""

filename = "notes.txt"
content = (
    "Hello from Python!\n"
    "This file was created using open() and write().\n"
    "File handling is a core skill for any developer.\n"
)

# 'w' mode creates the file if it doesn't exist, or overwrites it
with open(filename, "w") as file:
    file.write(content)

print(f"Wrote {len(content)} characters to '{filename}'.")
