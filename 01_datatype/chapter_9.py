essentieal_spices = {"cardimom","ginger","cinnamom"}
optional_spices = {"cloves","ginger","black_paper"}

all_spices = essentieal_spices | optional_spices
print(f"All Spices: {all_spices}")

common_spices = essentieal_spices & optional_spices
print(f"common Spices: {common_spices}")

only_in_essentials = essentieal_spices - optional_spices
print(f"Only In essentials: {only_in_essentials}")

# membership_test

print(f"Is cloves in Essential Spices ? {"cloves" in optional_spices}")
 
 