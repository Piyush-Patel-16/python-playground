essential_spices={"cardamom","ginger","cinnamon"}
optional_spices={"clove","ginger","black pepper"}

all_spices=essential_spices | optional_spices # "|" union operartor

print(all_spices)

commom_spices = essential_spices & optional_spices
print(commom_spices)

only_in_essential=essential_spices-optional_spices
print(f"only in essential:{only_in_essential}")

#membership test.
print(f"is clove in essential spices?:{'clove' in essential_spices}")




