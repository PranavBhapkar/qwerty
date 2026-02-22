def process_order(item, quantity):
    try:
        price = {"masala": 20}[item]
        if quantity is not int:
            raise ValueError("Please enter the number please ")
        cost = price * quantity
        print(f"TOtal cost is {cost}")
    except KeyError:
        print("sorry this chai is not in menu")
    except ValueError as e:
        print("Error :", e)
        

process_order("ginger", 2)
process_order("masala", "two")