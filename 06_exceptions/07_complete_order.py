class InvalidChaiError(Exception): pass

def bill(flavour, cups):
    menu = {"masala": 20, "ginger": 40}
    try:
        if flavour not in menu:
            raise InvalidChaiError(f"This {flavour} flavour is not in menue")
        if not isinstance(cups, int):
            raise InvalidChaiError("Cups must be an intiger")
        total = menu[flavour] * cups
        print(f"The bill for {cups} cups of {flavour} chai: {total} rupees")
    except Exception as e:
        print("Error : ",e)
    finally:
        print("Thank you for visiting our TeaShop")

bill("mint", 2)
bill("masala", "three")
bill("ginger", 2)