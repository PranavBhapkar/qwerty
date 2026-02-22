seat_type = input("Enter Your Seat Type (Sleeper/AC/General/Luxury): ").lower()

match seat_type:
    case "sleeper":
        print("Sleeper - Bed But no AC")
    case "ac":
        print("AC - Bed + AC")
    case "general":
        print("General - You Got a only seat\n Or Change to sleeper for Bed")
    case "luxury":
        print("Luxury - Bed + AC + Food")
    case _:
        print("Wrong Input")
    
