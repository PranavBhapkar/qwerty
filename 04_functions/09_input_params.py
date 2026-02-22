# chai = "Ginger chai"

# def prepare(order):
#     print("Preparing",order)

# prepare(chai)

chai = [1,2,3]
def edit_chai(cup):
    cup[1] = 42

edit_chai(chai)
print(chai)


def make_chai(tea,milk,sugar):
    print(tea,milk,sugar)

# make_chai("darjeeling","yes","Low")
# make_chai(tea="Green",milk="no",sugar="high")

def special_chai(*ingredients, **extras):
    print("ingredients: ",ingredients)
    print("Extras: ",extras)


# special_chai("Cinnamom", "Cardimum", sweetner="honey",fome="yes")

def chai_order(order=None):
    if order is None:
        order = []
    print(order)
chai_order(["Chai"])
chai_order(["coffe"])