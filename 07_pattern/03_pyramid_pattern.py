n = int(input("N="))

for i in range(1, n + 1):
    # print spaces
    for j in range(n - i):
        print(" ", end="")

    # print increasing numbers
    for j in range(1, i + 1):
        print(j, end="")

    # print decreasing numbers
    for j in range(i - 1, 0, -1):
        print(j, end="")

    print()