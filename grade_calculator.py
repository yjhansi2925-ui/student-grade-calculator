print("--- Student Grade & Percentage Calculator ---")

# 1. Ask for student details
name = input("Enter your name: ")
num_subjects = int(input("How many subjects do you have? "))

total_marks = 0

# 2. Loop through each subject to get marks
for i in range(1, num_subjects + 1):
    marks = float(input(f"Enter marks for Subject {i} (out of 100): "))
    total_marks += marks

# 3. Calculate percentage and grade
percentage = total_marks / num_subjects

if percentage >= 90:
    grade = "O (Outstanding)"
elif percentage >= 80:
    grade = "A+ (Excellent)"
elif percentage >= 70:
    grade = "A (Very Good)"
elif percentage >= 60:
    grade = "B (Good)"
else:
    grade = "Pass / Needs Improvement"

# 4. Show the final result
print("\n--- Result ---")
print(f"Student Name: {name}")
print(f"Total Marks: {total_marks} / {num_subjects * 100}")
print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {grade}")