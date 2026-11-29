'''
    This exercise talk about the nested for and nested if condition
'''
'''
Beginner level
Exercise 1 – Number comparison

Write a program:
1. Outer loop runs from 1 to 5.
2. Inner loop runs from 1 to 5.
3. If the outer number is greater than the inner number:
   - Check whether the outer number is even.
   - If even, print Greater and Even.
   - Otherwise, print Greater and Odd.
4. Otherwise, print Smaller or Equal.
'''
for outer in range(1, 6):
    for inner in range(1, 6):
        if outer > inner:
            if outer %2 == 0:
                print(outer, inner , "Greater and even")
            else:
                print(outer, inner ,"Greater and odd")
        else:
            print(outer, inner , "smaller and equal")

'''
Outer loop runs from 1 to 5.
Inner loop runs from 1 to 5.
If the outer number is even:
- If the inner number is even, print Both Even.
- Otherwise, print Outer Even, Inner Odd.
Otherwise:
- If the inner number is even, print Outer Odd, Inner Even.
- Otherwise, print Both Odd.
'''

for outer in range(1, 6):
    for inner in range(1, 6):
        if outer % 2 == 0:
            if inner % 2 == 0:
                print(outer, inner , "Both the outer and inner are even")
            else:
                print(outer, inner, "outer is even and inner is odd")
        else:
            if inner % 2 == 0:
                print(outer, inner, "Outer is odd and inner is even")
            else:
                print(outer, inner, "Both are odd")

'''
1. Outer loop runs from 1 to 5.
2. Inner loop runs from 1 to 10.
3. If the inner number is greater than 5:
   - If the outer number is greater than 3, print `Both Conditions Satisfied`.
   - Otherwise, print `Only Inner Condition Satisfied`.
4. Otherwise, print `Inner Number Below Range`.
'''
for outer in range(1, 6):
    for inner in range(1, 11):
        if inner > 5:
            if outer > 3:
                print(outer, inner, "Both conditions satisfied")
            else:
                print(outer, inner, "Only inner condition satisfied")
        else:
            print(outer, inner, "Number are below range")

'''
1. Outer loop runs from 1 to 5.
2. Inner loop runs from 1 to 10.
3. Calculate multiplication of both numbers.
4. If the result is greater than 10:
   - If the result is divisible by 2, print `Greater than 10 and Even`.
   - Otherwise, print `Greater than 10 and Odd`.
5. Otherwise, print `Result is 10 or Below`.
'''
for outer in range(1, 6):
    for inner in range(1, 11):
        result = outer * inner

        if result > 10:

            if result % 2 == 0:
                print(result, "Greater than 10  and even")

            else:
                print(result, "Greater than 10 and odd")

        else:
            print(result, "Result is 10 or Below")

'''
1. Outer loop runs from 2 to 10.
2. Inner loop runs from 2 to the outer number.
3. Check whether the outer number is divisible by the inner number.
4. If divisible:
   - Check whether both numbers are equal.
   - If equal, identify it as a possible prime number.
   - Otherwise, identify it as a composite number.
5. Avoid printing the same number multiple times.
'''
for outer in range(2, 11):
    is_prime = True

    for inner in range(2, outer):
        if outer % inner == 0:
            print(outer, "Composite Number")
            is_prime = False
            break

    if is_prime:
        print(outer, "Possible Prime Number")

'''
1. Outer loop runs from 1 to 5.
2. Inner loop runs from 1 to 5.
3. If the inner number is less than or equal to the outer number:
   - If the inner number is even, print `E`.
   - Otherwise, print `O`.
4. Otherwise, print `-`.
'''
for outer in range(1, 6):
    for inner in range(1, 6):
        if inner <= outer:
            if inner % 2 == 0:
                print("E", end = "")

            else:
                print("O", end = "")
        else:
            print("-", end = "")
    print()

'''
1. Outer loop runs from 1 to 20.
2. Inner loop runs from 1 to 20.
3. If the outer number is divisible by the inner number:
   - Check whether the inner number is divisible by 2.
   - If yes, print the outer number and its even factor.
   - Otherwise, print the outer number and its odd factor.
'''

for outer in range(1, 21):
    for inner in range(1, 21):

        if outer % inner == 0:

            if inner % 2 == 0:
                print(outer, "Even Factor:", inner)

            else:
                print(outer, "Odd Factor:", inner)


'''
1. Outer loop runs from 1 to 10.
2. Inner loop runs from 1 to 10.
3. If the sum of both numbers is greater than 10:
   - If the sum is divisible by 5, print `Valid Combination`.
   - Otherwise, print `Invalid Combination`.
4. Otherwise, print `Sum Below 10`.
'''

for outer in range(1, 11):
    for inner in range(1, 11):
        sum = inner + outer
        if sum > 10:
            if sum % 5 == 0:
                print(outer, inner, "Valid Combination")

            else:
                print(outer, inner, "Invalid Combination")
        else:
            print(outer, inner , "Sum below 10")

'''
1. Outer loop runs from 1 to 6.
2. Inner loop runs from 1 to 6.
3. If the inner number is less than or equal to the outer number:
   - If the outer and inner numbers are equal, print `*`.
   - Otherwise, print the inner number.
4. Otherwise, print a space.
'''

for outer in range (1, 7):
    for inner in range(1, 7):

        if inner <= outer:
            if inner == outer:
                print("*", end = "\n")
            else:
                print(inner, end = "")
        else:
            print(end = "")

'''
1. Outer loop runs from 1 to 10.
2. Inner loop runs from 1 to 10.
3. If the outer number is greater than 5:
   - If the inner number is greater than 5:
     - Check whether their sum is even.
     - If even, print `Valid Pair`.
     - Otherwise, print `Invalid Pair`.
   - Otherwise, print `Inner Number Below 6`.
4. Otherwise, print `Outer Number Below 6`.
'''

for outer in range(1, 11):
    for inner in range(1, 11):
        if outer > 5:
            if inner > 5:
                total = outer + inner
                if total % 2 == 0:
                    print("Valid Pair")
                else:
                    print("Invalid Pair")
            else:
                print(inner, "Inner number below 6")

        else:
            print(outer, "Outer number is below 6")