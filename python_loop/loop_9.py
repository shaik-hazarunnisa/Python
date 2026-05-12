num = int(input("Enter an integer: "))

while num >= 10:       
    total = 0
    while num > 0:
        digit = num % 10
        total += digit
        num //= 10
    num = total

print("Final single digit:", num)