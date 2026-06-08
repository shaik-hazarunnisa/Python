'''
11.	Enter a 16-bit value and print if parity (number of 1s) is even or odd.
Input: 0xAAAA
Output: Parity: Even


'''
value = 0xAAAA

# Count number of 1 bits
ones = value.bit_count()

if ones % 2 == 0:
    print("Parity: Even")
else:
    print("Parity: Odd")