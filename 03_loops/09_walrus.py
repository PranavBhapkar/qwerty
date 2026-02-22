# value = 13
# remainder = value % 5

# if remainder:
#     print(f"Not divisible, remainder is {remainder}")


# value = 13

# if remainder := value % 5:
#     print(f"Not divisible, remainder is {remainder}")

# available_size = ["small","medium","large"]

# if (request_size := input("Enter the Size")) in available_size :
#     print(f"Serving {request_size} Chai")
# else:
#     print(f"Size is Unavaiable - {request_size}")


flavours = ["masala","Ginger","lemon","mint"]

print("Avaiable Flavour ", flavours)

while(flavour := input("Choose YOur Flavour: "))  not in flavours:
    print(f"Sorry, {flavour} is not avaiable")

print(f"You Choose {flavour} Chai")