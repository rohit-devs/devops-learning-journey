"""
Task 1: Grade Checker
Reads a score from the user and prints the corresponding grade.
Grades: 90+ = A, 80-89 = B, 70-79 = C, 60-69 = D, below 60 = F
"""

score = int(input("Enter your score (0-100): "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")
