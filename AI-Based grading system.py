print("=== AI-BASED STUDENT GRADING SYSTEM ===")
student_id = input("Enter Student ID: ")
name = input("Enter Student Name: ")
course = input("Enter Course Name: ")
marks = float(input("Enter Marks Scored (%): "))
if marks < 0 or marks > 100:
    print("Error: Marks must be between 0 and 100.")
    exit()
if marks >= 80:
    grade = "A"
    remarks = "Excellent"
elif marks >= 70:
    grade = "B"
    remarks = "Very Good"
elif marks >= 60:
    grade = "C"
    remarks = "Good"
elif marks >= 50:
    grade = "D"
    remarks = "Fair"
elif marks >= 40:
    grade = "E"
    remarks = "Poor"
else:
    grade = "F"
    remarks = "Fail"
print("\n--- Student Grading Result ---")
print("Student ID:", student_id)
print("Name:", name)
print("Course:", course)
print("Marks Scored:", marks)
print("Grade:", grade)
print("Remarks:", remarks)
print("\n---Second method Student Grading Result ---")
print(f"Student ID: {student_id}")
print(f"Name: {name}")
print(f"Course: {course}")
print(f"Marks Scored: {marks}%")
print(f"Grade: {grade}")
print(f"Remarks: {remarks}")
print("\nThank you for using the AI-Based Student Grading System!")