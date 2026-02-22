class BaseChai:
    def __init__(self,type_):
        self.type = type_

    def prepare(self):
        print(f"preparing {self.type} chai....")

class maslalaChai(BaseChai):
    def add_spices(self):
        print("Adding Cardimom and ginger.")

class ChaiShop:
    chai_cls = BaseChai

    def __init__(self):
        self.chai = self.chai_cls("regular")

    def serve(self):
        print(f"Serving {self.chai.type} chai in the shop")
        self.chai.prepare()

class fancyChaiShop(ChaiShop):
    chai_cls = maslalaChai

shop = ChaiShop()
fancy = fancyChaiShop()
shop.serve()
fancy.serve() 
fancy.chai.add_spices()