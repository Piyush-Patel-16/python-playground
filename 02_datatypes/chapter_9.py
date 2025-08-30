#                                          DICTIONARY

chai_order = dict(type="masasla chai", size="large", sugar=2)
print(f"chai order:{chai_order}")

chai_order = dict(type="masala chai", size="large", sugar=2)
print(f"chai order: {chai_order}")

chai_recipe = {}

chai_recipe["base"] = "black tea"
chai_recipe["liquid"] = "milk"

print(f"chai base: {chai_recipe['base']}")

print(f"chai recipe: {chai_recipe}")

del chai_recipe["liquid"] # whole key-pair data was deleted

print(f"chai recipe: {chai_recipe}")

print(f"is there sugar in chai order? : {'sugar' in chai_order}")

chai_recipe2={'type':'ginger',
              'size':'small',
              'sugar':'3'}

# print(f"order details (keys):{chai_recipe2.keys()}")
# print(f"order details (values):{chai_recipe2.values()}")
# print(f"order details (items):{chai_recipe2.items()}")

last_item = chai_recipe2.popitem()
print(f"removed item from chai recipe 2:{last_item}")

extra_spices={"cardamom":"crushed",
              "ginger":"sliced"}

chai_recipe.update(extra_spices)

print(f"the updated chai recipe is:{chai_recipe}")

chai_size = chai_order["size"]
print(f"chai size is :{chai_size}")

customer_note= chai_order.get("customer_note","there's nothing what are you looking at ass")
print(f"the customer note is :{customer_note}")