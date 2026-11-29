

operator = input("Enter a operator (+, -, *, /): ")
number_1 = float(input("Enter the 1st number: "))
number_2 = float(input("Enter the 2nd number: "))

if operator == "+":
    result = number_1 + number_2
    print(f"{number_1} + {number_2} = {result:.2f}")
elif operator == "-":
    result = number_1 - number_2
    print(f"{number_1} - {number_2} = {result:.2f}")
elif operator == "*":
    result = number_1 * number_2
    print(f"{number_1} * {number_2} = {result:.2f}")
elif operator == "/":
    result = number_1 / number_2
    print(f"{number_1} / {number_2} = {result:.2f}")
else:
    print(f"{operator} is not a valid operator. Please use (+, -, *, or /).")