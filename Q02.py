# Q02: Floor division and modulus
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if b != 0:
    print("Floor division =", a // b)
    print("Modulus =", a % b)
else:
    print("Second number cannot be zero.")
