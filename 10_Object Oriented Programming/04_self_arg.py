class Chai:
    
    size = 150#ml
    
    def describe(self):
        return f"A chai cup of {self.size}ml"
    
    
cup = Chai()

print(cup.describe())
print(Chai.describe(cup))


print()
print()


cup_2 = Chai()
cup_2.size = 120
print(Chai.describe(cup_2))
print(cup_2.describe())
