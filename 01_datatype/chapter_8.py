ingredients = ["water","milk","black tea"]
ingredients.append("sugar")
print(f"ingredients are: {ingredients}")
ingredients.remove("water")
print(f"ingredients are: {ingredients}")

spice_options = ["ginger","cardamom"]
chai_ingredients = ["water","milk"]

chai_ingredients.extend(spice_options)
print(f"Chai : {chai_ingredients}")

chai_ingredients.insert(2,"black tea")
print(f"Chai : {chai_ingredients}")

last_added = chai_ingredients.pop()
print(last_added)
print(f"Chai : {chai_ingredients}")

chai_ingredients.reverse()
print(f"Chai : {chai_ingredients}")

chai_ingredients.sort()
print(f"Chai : {chai_ingredients}")

sugar_levels = [1,2,3,4,5]
print(f"Maximum Value: {max(sugar_levels)}")
print(f"Minimum Value: {min(sugar_levels)}")

based_liquid = ["water", "milk"]
extra_flavor = ["ginger"]

full_liquid_mix = based_liquid + extra_flavor
print(full_liquid_mix)

strong = ["black_tea","water"] * 3
print(f"Strong: {strong}")

row_spice = bytearray(b"CINNMOM")
print(f"Row: {row_spice}")
row_spice = row_spice.replace(b"CINN",b"CARD")
print(f"Row: {row_spice}")


