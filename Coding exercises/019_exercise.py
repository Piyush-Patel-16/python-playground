packing_list = ["t-shirts","jeans","toothbrush"]
print(packing_list)

packing_list.append("jacket")
print(packing_list)

packing_list.insert(0,"passport")
print(packing_list)

packing_list.remove('jeans')
print(packing_list)

last_removed = packing_list.pop()
print(last_removed)

packing_list.extend(["shoes","sunglasses"])
print(packing_list)

packing_list.sort()
print(packing_list)

new_list = packing_list +["hat","gloves"]
print(new_list)

duplicate = packing_list*2
print(duplicate)

str1 = "charger notebook headphones"
lst2 = str1.split()
print(lst2)


