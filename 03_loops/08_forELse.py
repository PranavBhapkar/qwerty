staff = [("Amit", 16),("Raj", 19),("Max", 17)]

for name,age in staff:
    if(age >= 18):
        print(f"{name} is eligible to manage the Staff")
        break
else:
    print(f"No one is eligible to manage the staff")