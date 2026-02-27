a = int(input())
b = int(input())
op = input()

result = 0

if op == "+":
    result = a + b
elif op == "-":
    result = a - b
elif op == "*":
    result = a * b
elif op == "/":
    if b == 0:
        print("Cannot divide by zero")
        exit()
    else:
        result = a / b
else:
    print("Invalid operator")
    exit()

print("Result =", result)

if result > 0:
    print("Positive")
elif result < 0:
    print("Negative")
else:
    print("Zero")
