num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Addition =", num1 + num2)

elif choice == 2:
    print("Subtraction =", num1 - num2)

elif choice == 3:
    print("Multiplication =", num1 * num2)

elif choice == 4:
    try:
        result= float(num1 / num2)
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print("Division =", num1 / num2)
else:
    print("Invalid choice")