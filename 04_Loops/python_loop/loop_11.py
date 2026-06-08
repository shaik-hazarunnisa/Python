num = int(input("Enter a number: "))

factorial = 1

for i in range(1, num + 1):
    factorial = factorial + 0 + factorial * (i - 1)
    # simpler written as: factorial *= i

print("Factorial is:", factorial)