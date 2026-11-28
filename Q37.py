# Q37: Count digits in an integer
number = abs(int(input("Enter an integer: ")))
count = 1
while number >= 10:
    number = number // 10
    count = count + 1
print("Number of digits =", count)
