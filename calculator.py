print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Modulus\n6. Power\n7. Square Root\n8. Factorial\n9. Natural Logarithm\n10. Logarithm Base 10\n11. Sine\n12. Cosine\n13. Tangent\n14. Degree to Radian Conversion\n15. Radian to Degree Conversion\n16. Exit")
operation= int(input("Select the operation:\n"))

if operation in (1, 2, 3, 4, 5, 6):
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if operation == 1:
        print(f"{num1} + {num2} = {num1 + num2}")

    elif operation == 2:
        print(f"{num1} - {num2} = {num1 - num2}")

    elif operation == 3:
        print(f"{num1} * {num2} = {num1 * num2}")

    elif operation == 4:
        if num2 != 0:
            print(f"{num1} / {num2} = {num1 / num2}")
        else:
            print("Error: Division by zero is not allowed.")

    elif operation == 5:
        print(f"{num1} % {num2} = {num1 % num2}")
    elif operation == 6:
        print(f"{num1} ^ {num2} = {num1 ** num2}")
elif operation in (7, 8, 9, 10, 11, 12, 13, 14, 15):
    num1= float(input("Enter the number: "))
    import math
    if operation == 7:
        print(f"Square root of {num1} = {math.sqrt(num1)}")
    elif operation == 8:
        if num1 >= 0 and num1.is_integer():
            print(f"Factorial of {int(num1)} = {math.factorial(int(num1))}")
        else:
            print("Error: Factorial is not defined for negative numbers or non-integers.")
    elif operation == 9:
        if num1 > 0:
            print(f"Natural logarithm of {num1} = {math.log(num1)}")
        else:
            print("Error: Natural logarithm is only defined for positive numbers.")
    elif operation == 10:
        if num1 > 0:
            print(f"Logarithm base 10 of {num1} = {math.log10(num1)}")
        else:
            print("Error: Logarithm base 10 is only defined for positive numbers.")
    elif operation == 11:
        print(f"sin({num1}°) = {math.sin(math.radians(num1))}")
    elif operation == 12:
        print(f"cos({num1}°) = {math.cos(math.radians(num1))}")
    elif operation == 13:
        print(f"tan({num1}°) = {math.tan(math.radians(num1))}")
    elif operation == 14:
        print(f"{num1} degrees = {math.radians(num1)} radians")
    elif operation == 15:
        print(f"{num1} radians = {math.degrees(num1)} degrees")
elif operation == 16:
    print("Exiting the calculator. Goodbye!")
else:
    print("Invalid operation selected.")


