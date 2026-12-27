'''
1. Use a for loop to iterate through all marks.
2. Use if-elif-else to assign grades:
   - 90 and above: A
   - 75–89: B
   - 50–74: C
   - Below 50: Fail
3. Use nested if to identify students who passed with distinction.
4. Use continue to skip marks below 30.
5. Use break when you encounter a mark of 98.
6. Calculate total and average marks.
7. Use list comprehension to create a list of passed marks.
8. Use slicing to display the first five marks.
'''

# # Exercise 1 - Student Marks Analysis
#
# # LIST - Student marks
# marks = [85, 45, 92, 30, 76, 55, 98, 25, 67, 88]
#
#
# # TASK 1, 2, 3, 4, 5 - Loop, conditions and loop control
#
# print("========== STUDENT GRADES ==========")
#
# for mark in marks:
#
#     # Skip marks below 30
#     if mark < 30:
#         continue
#
#     # Stop when mark is 98
#     if mark == 98:
#         print("Mark 98 encountered. Stopping loop.")
#         break
#
#     # Assign grades
#     if mark >= 90:
#         grade = "A"
#
#         # Nested if - Distinction
#         if mark >= 90:
#             print(mark, "- Grade A - Distinction")
#
#     elif mark >= 75:
#         grade = "B"
#
#     elif mark >= 50:
#         grade = "C"
#
#     else:
#         grade = "Fail"
#
#     print("Mark:", mark, "| Grade:", grade)
#
#
# # TASK 6 - Calculate total and average
#
# print("\n========== TOTAL AND AVERAGE ==========")
#
# total = sum(marks)
# average = total / len(marks)
#
# print("Total Marks:", total)
# print("Average Marks:", average)
#
#
# # TASK 7 - List comprehension
# # Create a list of passed marks
#
# passed_marks = [
#     mark for mark in marks
#     if mark >= 50
# ]
#
# print("\n========== PASSED MARKS ==========")
# print(passed_marks)
#
#
# # TASK 8 - List slicing
# # Display first five marks
#
# first_five_marks = marks[:5]
#
# print("\n========== FIRST FIVE MARKS ==========")
# print(first_five_marks)

'''
Requirements:
1. Display employee details using nested loops.
2. Find employees earning above ₹50,000.
3. Use nested if-else to check salary eligibility and experience.
4. Use while to iterate through employee records using an index.
5. Use break when you find Kumar.
6. Use continue to skip employees earning below ₹40,000.
7. Add a new employee using append().
8. Use list comprehension to extract employee names.
9. Sort employees based on salary.
'''
employees = [
    ["Arun", 45000, 3],
    ["Bala", 65000, 7],
    ["Kumar", 75000, 9],
    ["Ravi", 35000, 2],
    ["Suresh", 55000, 6]
]
print(employees)

for name, salary, experience in employees:
    if salary > 50000:
        print(name, salary)
employees = True
while True:
    if name == "Kumar":
        break
    else:
        continue
employees.append("Nanndha", 50000, 4)


