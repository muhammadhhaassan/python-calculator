number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

addition_result = number1 + number2
multiplication_result = number1 * number2
subtraction_result = number1 - number2

print("Addition:", addition_result)
print("Multiplication:", multiplication_result)
print("Subtraction:", subtraction_result)

if number2 != 0:
    division_result = number1 / number2
    print("Division:", division_result)
else:
    print("Division: Cannot divide by zero")
