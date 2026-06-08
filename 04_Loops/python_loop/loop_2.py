num = int(input("Enter a number: "))

for i in range(1, 11):
    result = 0
    for j in range(i):
        result += num
        print(num, "x", i, "=", result)