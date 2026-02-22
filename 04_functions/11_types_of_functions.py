def pure_chai(cups):
    return cups * 10

total_chai = 0


#impure function
def impure_Chai(cups):
    global total_chai
    total_chai += cups

def pour_chai(n):
    if n == 0:
        return "All cups pour"
    return pour_chai(n-1)

# print(pour_chai(4))

chai_type = ["light","kadak","ginger","kadak"]

strong_chai = list(filter(lambda chai: chai != "kadak",chai_type))

# print(strong_chai)
row = 5

