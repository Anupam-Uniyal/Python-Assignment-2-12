# Q10: Sum of digits of a two-digit number
number = abs(int(input("Enter a two-digit number: ")))
tens = number // 10
ones = number % 10
print("Sum of digits =", tens + ones)
