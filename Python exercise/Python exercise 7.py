'''
This exercise consists of for, while, if and else condition.
'''

'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the sum of both numbers.
4. If the sum is greater than 5:
   - If the sum is divisible by 2, print `Valid Combination`.
   - Else, print `Invalid Combination`.
5. Else, print `Sum Below 5`.
'''

for outer in range(1, 6):
    i = 1
    while i < 6:
        i += 1
        total = outer + i
        if total > 5:
            if total % 2 == 0:
                print(outer, i , "Valid combination")
            else:
                print(outer, i, "Invalid combination")
        else:
            print(outer, i, "Sum below 5")


'''
1. Outer `for` loop runs from 1 to 5.
2. Inner `while` loop runs from 1 to 5.
3. Calculate the product of both numbers.
4. If the product is greater than 10:
   - If the product is even, print `Large Even Number`.
   - Else, print `Large Odd Number`.
5. Else, print `Product Below 10`.
'''
for outer in range(1, 6):
    i = 1
    while i < 6:
        product = i * outer

        if product > 10:
            if product % 2 == 0:
                print(product, "Large Even number")

            else:
                print(product, "Large odd number")

        else:
            print(product, "The product below 10")

        i += 1
