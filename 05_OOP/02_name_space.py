class Chai:
    origin = "India"

print(Chai.origin)

Chai.is_hot = True
print(Chai.is_hot)

#creating objects fron class Chai

masala = Chai()
print(f"masala {masala.origin}")
print(f"masala {masala.is_hot}")

masala.is_hot = False

print(f"class: {Chai.is_hot}")
print(f"class: {masala.is_hot}")

masala.flavour = "Masala"

print(masala.flavour)