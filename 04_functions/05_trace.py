def add_vat(price, vat_rate):
    return price * (100 + vat_rate)/100

orders = [100,150,300]

for price in orders:
    finalAmount = add_vat(price, 10)
    print(f"Original Value is {price}, Final is {finalAmount}")