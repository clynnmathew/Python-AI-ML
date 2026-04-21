print("Basic Calculator")

num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))

print("Choose operation")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Choose your operation 1/2/3/4 ")

if choice == "1":
    result = num1+num2
    print("Result is ", result)
elif choice == "2":
    result = num1-num2
    print(f"Result is {result}")
elif choice == "3":
    result = num1*num2
    print("Result is ", result)
elif choice == "4":
    if num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        result = num1/num2
        print("Result is ", result)
else:
    print("Invalid choice")
