def serve_chai():
    chai_type = "Masala" #local scope
    print(f"Inside function: {chai_type}")

chai_type = "Lemon"
# serve_chai()
# print(f"Outside Finction: {chai_type}")

def chai_counter():
    chai_order = "lemon"
    def print_order():
        chai_order = "ginger"
        print("Inner:",chai_order)
    print_order()
    print(f"Outer: ",chai_order)

chai_order = "Tulsi"
chai_counter()
print(f"Global: ",chai_order)