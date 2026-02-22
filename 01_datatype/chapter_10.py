
chai_order = dict(type="Masala Chai",size="Large",sugar=2)
print(f"Chai order: {chai_order}")

chai_recipe = {}

chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

print(f"Recipe base : {chai_recipe['base']}")
print(f"Recipe  : {chai_recipe}")
del chai_recipe["liquid"]
print(f"Recipe  : {chai_recipe}")

print(f"IS sugar in the order? {"sugar" in chai_order}")

chai_order = {"type":"Ginger tea","size":"Medium","sugar":1}

# print(f"Order details (keys): {chai_order.keys()}")
# print(f"Order details (value): {chai_order.values()}")
# print(f"Order details (items): {chai_order.items()}")

last_item = chai_order.popitem()
print(f"Removed Last Item: {last_item}")

extra_spices = {"cardamom":"crushed","ginger":"sliced"}
chai_recipe.update(extra_spices)
print(f"Updeted Chai recipe: {chai_recipe}")

# size = chai_order["size"]
# print(f"Chai size is : {size}")


note = chai_order.get("note","NO note")
print(f"Chai note is : {note}")

chai_recipe["base2"] = "tea leaves"
print(chai_recipe)