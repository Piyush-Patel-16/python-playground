my_cart=["apples","bananas","milk"]
print(my_cart)

my_cart.append("bread")
print(my_cart)

my_cart.insert(0,"ketchup")
print(my_cart)

my_cart.remove("bananas")
print(my_cart)

removed_item=my_cart.pop()
print(removed_item)

my_cart.extend(["rice","butter"])
print(my_cart)

my_cart.sort()
print(my_cart)

my_cart.reverse()
print(my_cart)

list1=["juice","jam"]
new_cart=my_cart+list1
print(new_cart)

dup=my_cart*2
print(dup)
# coverted a string to list.
str2="tomato cucumber spinach"
list1=str2.split()
print(list1)
