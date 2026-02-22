n = int(input("N="))

# for i in range(n):
#     for j in range(i+1):
#         print("*", end="")

#     print()


# for i in range(n):
#     for j in range(i+1):
#         print(i+1, end="")
#     print()

# ch = ord("A")
# for i in range(n):
#     for j in range(i+1):
#         print(chr(ch), end="")
#     print()
#     ch += 1

# for i in range(n):
#     for j in range(i+1):
#         print(j+1, end=" ")
#     print()

# for i in range(n):
#     for j in range(i+1, 0, -1):
#         print(j, end="")
#     print()

# num = 1
# for i in range(n):
#     for j in range(i+1):
#         print(num, end=" ")
#         num += 1
#     print()
    
# ch = ord("A")
# for i in range(n):
#     for j in range(i+1):
#         print(chr(ch), end="")
#         ch += 1
#     print()

# for i in range(n):
#     ch = ord("A") + i
#     for j in range(i+1):
#         print(chr(ch - j), end="")
#     print()

# for i in range(n):
#     for j in range(i):
#         print(" ",end="")
#     for j in range(n-i):
#         print(i+1 , end="")
#     print()
    
ch = ord("A")
for i in range(n):
    for j in range(i):
        print(" ", end="")
    for j in range(n-i):
        print(chr(ch), end="")
    ch += 1
    print()