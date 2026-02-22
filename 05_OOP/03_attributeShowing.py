# if the property is dose not avaiable in class but you create in object and delete it then try to use it you get error
#But you have a proberty in class and you create new Attribute using this property and delete it then the original value of that attribute of that property is arrived 


class Chai:
    temperature = "hot"
    strenght = "Strong"

cutting = Chai()
print(cutting.temperature)

cutting.temperature = "mild"
cutting.cup = "small"
print("After Changing",cutting.temperature)
print("cup Size is",cutting.cup)
print("Direct From Class ",Chai.temperature)

del cutting.temperature
# del cutting.cup
print(cutting.temperature)
print(cutting.cup)