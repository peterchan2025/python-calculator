"""This program asks the user to input two numbers and a mathematical operation
      (addition, subtraction, multiplication, or division).
    - It then performs the operation and prints the result.
"""

# Ask for user inputs
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

# Perform calculation
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Division by zero!"
else:
    result = "Invalid operation!"

# Display result
print(f"{num1} {operation} {num2} = {result}")
