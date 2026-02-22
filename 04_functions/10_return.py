# def make_chai():
#     return "here is your masala Chai"

# return_value = make_chai()
# print(return_value)

def sold_cups():
    return 120

total = sold_cups()
# print(total)

def chai_status(cup_left):
    if cup_left == 0:
        return "Sorry chai over"
    return "Chai is ready"
    
# print(chai_status(0))
# print(chai_status(5))

def chai_report():
    return 100,20

sold, remaining = chai_report()

print("sold", sold)
print("remaining", remaining)