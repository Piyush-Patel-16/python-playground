customer={"name":"John Doe",
          "age":32,
          "city":"New York"}
print(customer)

customer["email"]="john.doe@example.com"
customer["phone"]="123-456-7890"
print(customer)

print(customer["name"])
print(customer["city"])

print("email" in customer)

del customer["age"]
print(customer)

print(customer.keys())
print(customer.values())
print(customer.items())

removed_item=customer.popitem()
print(removed_item)

print(customer.get("membership"))


update1={"address":"221B Baker Street"}
customer.update(update1)
print(customer)


# a=5
# b=5
# id(a)==id(b) ---> it is true


# output of following
#  True and False
#  is false


# what does this return
# "pyhton"[0]
# output is 
# p


# what does the key() method
# a view object of all keys

