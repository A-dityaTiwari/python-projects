# This is a mini project made by using Python

# Calculator
#Concepts covered:
    # 1.variables
    # 2.Input and Output
    # 3.Arithmatic Operators
    # 4.Data types
    # Conditional Statements

# Project Features:
    #  1.It takes a value and then arithmetic operator from user as input
    #  2. Then it permforms arithmetic operations and show result as output
# Logic Flow
    # Start the programme
    # Enter the value and operator
    # Press enter and see results
print("=== MINI CALCULATOR ===")
try:
    a=float(input("Enter First Number:"))
    b=input("Enter Operator:")
    c=float(input("Enter Second Number:"))
except ValueError:
    print("Invalid input! Please enter numeric values")
    exit()
if b == "+":
    result = (a + c)
elif b == "-":
    result = (a - c)
elif b == "*":
    result = (a * c)
elif b == "**":
    result = (a**c)
elif b == "%":
    if c == 0:
        result = "Not Defined"
    else:
        result = (a%c)
elif b == "/":
    if c == 0:
        result = "Not Defined"
    else:
        result = (a/c)
elif b == "//":
    if c == 0:
        result = "Not Defined"
    else:
        result = (a//c)
else:
    result="Invalid Operator"

print(f"Result: {result:,}" if isinstance(result, (int,float)) else f"Result: {result}")
