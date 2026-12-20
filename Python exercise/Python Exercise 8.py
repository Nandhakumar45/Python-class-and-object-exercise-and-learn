#1
# numbers = [10, 15, 20, 25, 30]
#
# for num in numbers:
#     if num % 2 == 0:
#         print(num, "Even")
#
#     else:
#         print(num, "odd")

#2

# numbers = [10, -5, 0, 20, -15, 0, 30]
#
# positive_count = 0
# negative_count = 0
# zero_count = 0
#
# for num in numbers:
#     if num > 0:
#         positive_count += 1
#         print(num, "The value is greater than zero")
#
#     elif num == 0:
#         zero_count += 1
#         print(num, "The value is equal to zero")
#
#     else:
#         negative_count += 1
#         print(num, "The value is less than zero")
#
# print("Positive count:", positive_count)
# print("Negative count:", negative_count)
# print("Zero count:", zero_count)

#3
# numbers = [10, 60, 45, 80, 25, 90, 35, 70]
#
# greater_numbers = []
#
# for num in numbers:
#     if num > 50:
#         greater_numbers.append(num)
#
# print("Numbers greater than 50:")
# print(greater_numbers)

#4
# numbers = list(range(1, 16))
# for num in numbers:
#     if num % 5 == 0:
#         continue
#     print(num)


#5
# numbers = [10, 15, 20, 25, 30, 35]
#
# for num in numbers:
#     if num == 25:
#         break
#     print(num)

#6
# # Create a list of 5 numbers
# numbers = [25, 80, 45, 90, 60]
#
# # Assume the first element is the largest
# largest = numbers[0]
#
# # Compare remaining numbers
# for num in numbers:
#     if num > largest:
#         largest = num
#
# # Display the largest number
# print("Largest number is:", largest)

#7
# numbers = [10, 20, 30, 40, 50]
# original_list = numbers
# reversed_list = numbers[::-1]
#
# print(original_list)
# print(reversed_list)

#8
# for i in range(6):
#     for j in range(1, i + 1):
#         print("*",  end="")
#     print()

#9
# students = [
#     ["John", 85, 90, 88],
#     ["Alice", 92, 87, 95],
#     ["Bob", 78, 80, 84]
# ]
#
# for student in students:
#     total = 0
#
#     print("Student Name:", student[0])
#     print("Marks:")
#
#     for mark in student[1:]:
#         print(mark)
#         total += mark
#
#     print("Total Marks:", total)
#     print()

#10
# secret_number = 25
# while True:
#     guess = int(input("Enter a number:"))
#     if guess > 25:
#         print("Too high")
#
#     elif guess < 25:
#         print("Too low")
#
#     else:
#         print("Correct answer")
#         break
#1
# numbers = [10, 15, 20, 25, 30]
#
# even_numbers = []
# odd_numbers = []
#
# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)
#     else:
#         odd_numbers.append(num)
#
# print("Even numbers:", even_numbers)
# print("Odd numbers:", odd_numbers)

#2
# numbers = [20, 45, 60, 75, 30, 90]
#
# greater = []
#
# for num in numbers:
#     if num > 50:
#         greater.append(num)
#
# print("Numbers greater than 50:", greater)

#3
# for i in range(1, 21):
#     if i % 5 != 0:
#         print(i)

#4
# numbers = [10, 15, 20, 25, 30, 35]
#
# num = []
#
# for i in numbers:
#     num.append(i)
#     if i == 25:
#         print(num)
#         print("Number found")
#         break

#5
# student = ("Arun", 22, 75)
# print("Name", student[0])
# print("Age", student[1])
#
# name, age, marks = student
# print("Marks", marks)
# if marks > 50:
#     print("Result: Pass")
# else:
#     print("Result: Fail")

#6
# numbers = [10, 20, 10, 30, 20, 40]
#
# unique_numbers = set()
#
# for num in numbers:
#     unique_numbers.add(num)
#
# print("Unique numbers:", unique_numbers)

#7
# shopping_list = []
# shopping_list.append("Milk")
# shopping_list.append("Bread")
# shopping_list.append("Eggs")
# #print(shopping_list)
# shopping_list.remove("Bread")
# #print(shopping_list)
#
# if "Milk" in shopping_list:
#     print("Milk available")
#
# for item in shopping_list:
#     print(item)

#10
# students = [
#     ("Arun", 75),
#     ("Bala", 40),
#     ("Charan", 85)
# ]
#
# for name, marks in students:
#     if marks >= 50:
#         print(name, marks, "Pass")
#     else:
#         print(name, marks, "Fail")























