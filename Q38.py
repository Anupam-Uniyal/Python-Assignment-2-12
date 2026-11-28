# Q38: Sum of digits
number = abs(int(input("Enter an integer: ")))
total = 0
while number > 0:
    total = total + number % 10
    number = number // 10
print("Sum of digits =", total)
