masala_spices=('cardamom','cloves','cinnamon')
(spice1,spice2,spice3)=masala_spices

print(f"main masala spices:{spice1},{spice2},{spice3}")

ginger_ratio,cardamom_ratio=(2,1)
print(f"the ratio of ginger and cardamom is :{ginger_ratio,cardamom_ratio}")
# membership 

print(f"is ginger in masala spice?:{'ginger' in masala_spices}")
print(f"is cinnamon in masala spice?:{'cinnamon' in masala_spices}")
print(f"is Cinnamon in masala spice?:{'Cinnamon' in masala_spices}")

#LISTS OR ARRAYS

ingredients=['water','milk','black tea']

ingredients.append('sugar')
ingredients.append('ginger')
ingredients.append('cinnamon')
print(f"ingredients are:{ingredients}")
ingredients.remove('water')

print(f"ingredients are:{ingredients}")

spice_option=['ginger','cardamom']
chai_ingredients=['water','milk']

chai_ingredients.extend(spice_option)

print(f"chai:{chai_ingredients}")

chai_ingredients.insert(2,"black tea")
print(f"chai:{chai_ingredients}")

chai_ingredients.reverse()

print(f"chai:{chai_ingredients}")

chai_ingredients.sort()

print(f"chai:{chai_ingredients}")


sugar_levels=[1,2,3,4,5,6]

print(f"maxium sugar level:{max(sugar_levels)}")
print(f"minimum sugar level:{min(sugar_levels)}")

base_liqiud=["water","milk"]
extra_flavour=["ginger","cardamom"]

full_liquid_mix = base_liqiud + extra_flavour # here '+' was'nt suppose to do this ,called operator
# overload

print(f"liquid mix:{full_liquid_mix}")

strong_brew=["black tea"]*3
print(f"strong brew is:{strong_brew}")

from operator import itemgetter

raw_spice=bytearray(b"cinnamon")

raw_spice=raw_spice.replace(b"cinna",b"card")

print(f"ra spice is:{raw_spice}")

