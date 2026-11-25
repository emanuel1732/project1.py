# Function to ensure the teacher enters valid marks between 0 and 100
def get_valid_mark(subject):
    while True:
        try:
            mark = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Invalid input! Please enter a number between 0 and 100.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")

# 1. Accept the student's name 
student_name = input("Enter student's name: ")

# 2. Accept marks for all five subjects
mathematics = get_valid_mark("Mathematics")
english = get_valid_mark("English")
kiswahili = get_valid_mark("Kiswahili")
science = get_valid_mark("Science")
social_studies = get_valid_mark("Social Studies")

# Calculate the total marks
total = mathematics + english + kiswahili + science + social_studies

# Calculate the average marks
average = total / 5

# 5. Determine the student's grade///switch case
if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "E"

# 6. Display the student report
print("\n==================================")
print("         STUDENT REPORT")
print("==================================")
print(f"Student Name   : {student_name}")
print("----------------------------------")
print(f"Mathematics    : {mathematics}")
print(f"English        : {english}")
print(f"Kiswahili      : {kiswahili}")
print(f"Science        : {science}")
print(f"Social Studies : {social_studies}")
print("----------------------------------")
print(f"Total Marks    : {total} / 500")
print(f"Average Marks  : {average:}")
print(f"Grade          : {grade}")
print("==================================")

