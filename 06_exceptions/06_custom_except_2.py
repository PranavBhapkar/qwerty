class OutofIngridientsError(Exception):
    pass

def make_Chai(milk, sugar):
    if milk == 0 or sugar == 0:
        raise OutofIngridientsError("Missing milk or sugar")
    print("chai is ready")

make_Chai(0,1)