def updaye_order():
    chai_type = "Elichi"

    def kitchen():
        nonlocal chai_type
        chai_type = "Keser"
    kitchen()
    print("After kitchin update", chai_type)

updaye_order()