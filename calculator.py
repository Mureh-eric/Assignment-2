# Simple Calculator Program

print("Simple Calculator")
print()

# Get the first number
first = input("Enter first number: ")

# Get the second number  
second = input("Enter second number: ")

# Get the operation
print("Choose operation: +, -, *, /")
operation = input("Enter operation: ")

# Convert to numbers and calculate
try:
    num1 = float(first)
    num2 = float(second)
    
    if operation == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
        
    elif operation == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
        
    elif operation == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
        
    elif operation == "/":
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
            
    else:
        print("Invalid operation!")
        
except:
    print("Please enter valid numbers!") 