def brew_chai(flaour):
    if flaour not in ["masala","ginger","elichi"]:
        raise ValueError("Unsupported Chai flavor..")
    print(f"Brewing {flaour} chai..")

brew_chai("mint")