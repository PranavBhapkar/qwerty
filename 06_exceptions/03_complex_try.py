def serveChai(flavour):
    try:
        print(f"Preparing {flavour} chai...")
        if flavour == "unknown":
            raise ValueError("We don't kenow that flavour")
    except ValueError as e:
        print("Error: ",e)
    else:
        print(f"{flavour} chai is served")
    finally:
        print("next customer plaese")

serveChai("masala")
serveChai("unknown")