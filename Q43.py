# Q43: Multiplication tables from 1 to 10
for number in range(1, 11):
    for i in range(1, 11):
        print(number * i, end="\t")
    print()
