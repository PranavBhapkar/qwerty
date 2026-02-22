class Chai:
    def __init__(self, type_, strenght):
        self.type = type_
        self.strenght = strenght


# class GIngerChau(Chai):
#     def __init__(self, type_, strenght, spice_level):
#         self.type = type_
#         self.strenght = strenght
#         self.spice_livel = spice_level

# class GingerChai(Chai):
#     def __init__(self, type_, strenght, spice_level):
#         Chai.__init__(self,type_,strenght)
#         self.spice_livel = spice_level


class GingerChai(Chai):
    def __init__(self,type_,strenght,spice_level):
        super().__init__(type_,strenght)
        self.spice_level = spice_level
        