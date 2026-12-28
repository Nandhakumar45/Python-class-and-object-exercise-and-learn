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

# ==========================================
# EXERCISE 2 - EMPLOYEE SALARY MANAGEMENT
# ==========================================

# Initial employee data
# Format: [Name, Salary, Experience]

# employees = [
#     ["Arun", 45000, 3],
#     ["Bala", 65000, 7],
#     ["Kumar", 75000, 9],
#     ["Ravi", 35000, 2],
#     ["Suresh", 55000, 6]
# ]
#
#
# # TASK 1 - Display employee details using nested loops
#
# print("\n========== EMPLOYEE DETAILS ==========")
#
# labels = ["Name", "Salary", "Experience"]
#
# for employee in employees:
#
#     for i in range(len(employee)):
#         print(labels[i], ":", employee[i])
#
#     print("------------------------")
#
#
# # TASK 2 - Find employees earning above 50000
#
# print("\n========== SALARY ABOVE 50000 ==========")
#
# for employee in employees:
#
#     if employee[1] > 50000:
#         print(employee[0], "-", employee[1])
#
#
# # TASK 3 - Nested if-else: Salary eligibility and experience
#
# print("\n========== EMPLOYEE ELIGIBILITY ==========")
#
# for employee in employees:
#
#     name = employee[0]
#     salary = employee[1]
#     experience = employee[2]
#
#     if salary >= 50000:
#
#         if experience >= 5:
#             print(name, "- Eligible")
#         else:
#             print(name, "- Not eligible: Insufficient experience")
#
#     else:
#         print(name, "- Not eligible: Salary below 50000")
#
#
# # TASK 4 - While loop using index
#
# print("\n========== WHILE LOOP ==========")
#
# index = 0
#
# while index < len(employees):
#
#     print("Employee:", employees[index][0])
#     print("Salary:", employees[index][1])
#
#     index += 1
#
#
# # TASK 5 - Break when employee name is Kumar
#
# print("\n========== BREAK EXAMPLE ==========")
#
# for employee in employees:
#
#     if employee[0] == "Kumar":
#         print("Kumar found. Stopping the loop.")
#         break
#
#     print("Checking employee:", employee[0])
#
#
# # TASK 6 - Continue to skip salary below 40000
#
# print("\n========== CONTINUE EXAMPLE ==========")
#
# for employee in employees:
#
#     if employee[1] < 40000:
#         continue
#
#     print(employee[0], "-", employee[1])
#
#
# # TASK 7 - Add a new employee using append()
#
# print("\n========== ADD NEW EMPLOYEE ==========")
#
# new_employee = ["Vijay", 60000, 5]
#
# employees.append(new_employee)
#
# print("New employee added successfully!")
# print(employees)
#
#
# # TASK 8 - List comprehension to extract employee names
#
# print("\n========== EMPLOYEE NAMES ==========")
#
# employee_names = [
#     employee[0]
#     for employee in employees
# ]
#
# print(employee_names)
#
#
# # TASK 9 - Sort employees based on salary
#
# print("\n========== SORT BY SALARY ==========")
#
# employees.sort(key=lambda employee: employee[1])
#
# for employee in employees:
#     print(employee[0], "-", employee[1])
#
#
# print("\n========== PROGRAM COMPLETED ==========")


'''
1. Display all subjects using a for loop.
2. Access the first and last subjects using indexing.
3. Use slicing to display the first three subjects.
4. Check whether Python exists using if-else.
5. Use nested conditions to check whether a subject belongs to programming or testing.
6. Use tuple unpacking for the first four subjects.
7. Use count() and index() methods.
8. Use break when you find Selenium.
9. Create a new tuple by combining another tuple of subjects.
'''


# subjects = (
#     "Python",
#     "Java",
#     "SQL",
#     "Testing",
#     "Selenium",
#     "Playwright"
# )
#
# # 1. Display all subjects
# print("----- All Subjects -----")
#
# for subject in subjects:
#     print(subject)
#
#
# # 2. First and last elements
# print("\nFirst Subject:", subjects[0])
# print("Last Subject:", subjects[-1])
#
#
# # 3. Slicing - First three subjects
# print("\nFirst Three Subjects:", subjects[:3])
#
#
# # 4. Check whether Python exists
# print("\n----- Membership Check -----")
#
# if "Python" in subjects:
#     print("Python is Available")
# else:
#     print("Python is Not Available")
#
#
# # 5. Nested conditions
# print("\n----- Subject Categories -----")
#
# for subject in subjects:
#
#     if subject in ("Python", "Java", "SQL"):
#
#         if subject == "Python":
#             print(subject, "- Programming Language")
#
#         else:
#             print(subject, "- Programming Language")
#
#     else:
#
#         if subject == "Testing":
#             print(subject, "- Testing Category")
#
#         else:
#             print(subject, "- Testing Tool")
#
#
# # 6. Tuple unpacking
# print("\n----- Tuple Unpacking -----")
#
# python, java, sql, testing = subjects[:4]
#
# print(python)
# print(java)
# print(sql)
# print(testing)
#
#
# # 7. count() and index()
# print("\n----- Tuple Methods -----")
#
# print("Python Count:", subjects.count("Python"))
# print("SQL Index:", subjects.index("SQL"))
#
#
# # 8. Break when Selenium is found
# print("\n----- Break Example -----")
#
# for subject in subjects:
#
#     if subject == "Selenium":
#         print("Selenium Found!")
#         break
#
#     print("Checking:", subject)
#
#
# # 9. Combine two tuples
# print("\n----- Tuple Combination -----")
#
# new_subjects = ("C++", "JavaScript")
#
# combined_subjects = subjects + new_subjects
#
# print(combined_subjects)

'''
Create a dictionary containing five employees and their salaries. 
Print employees earning more than ₹30,000.
'''

# employees = {
#     101:
# {
#     "name" : "Nandha",
#     "salary" : 23000
# },
#     102:
# {
#     "name" : "kumar",
#     "salary" : 83000
# },
#     103:
# {
#     "name" : "Arun",
#     "salary" : 43000
# },
#     104:
# {
#     "name" : "david",
#     "salary" : 13000
# },
#     105:
# {
#     "name" : "Micheal",
#     "salary" : 93000
# },
# }
#
# for name, amount in employees.items():
#     if amount > 30000:
#         print(f"More than 30000 {amount} and name{name}")
#
#     else:
#         print(f"More than 30000 {amount} and name{name}")

'''
Create a dictionary containing five students and their marks. 
Print only students who scored between 50 and 80.
'''
students = {
    101:
{
    "name" : "Nandha",
    "Mark" : 45
},
    102:
{
    "name" : "kumar",
    "Mark" : 55
},
    103:
{
    "name" : "Arun",
    "Mark" : 85
},
    104:
{
    "name" : "david",
    "Mark" : 66
},
    105:
{
    "name" : "Micheal",
    "Mark" : 55
},
}

for name, marks in students.items():
    mark = list[marks]
    lowest = min(mark)
    highest = max(mark)
print(f"The lowest mark {lowest}")
print(f"The highest mark {highest}")