n = int(input("Enter the size of the square pattern: "))

# for i in range(n):
#     for j in range(n):
#         print("*",end=" ")
#     print()



# for i in range(n):
#     for j in range(n):
#         print(chr(65 + j), end="")
#     print()

ch = ord("A")

for i in range(n):
    for j in range(n):
        print(chr(ch), end="")
        ch += 1

    print()