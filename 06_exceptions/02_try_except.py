chai_menu = {"masala": 30, "ginger": 40}

try:
    chai_menu["elichi"]
except KeyError:
    print("the key that you are try to access dose not exist")