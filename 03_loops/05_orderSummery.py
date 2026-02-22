names = ["pranav","Aditya","Prasad","Rohit"]
bill = [123,54,69,100]

for name, amount in zip(names,bill):
    print(f"{name} paid Rs.{amount}")