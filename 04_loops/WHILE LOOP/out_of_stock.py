flavours =["ginger","out of stock","lemon","discontinued","tulsi"]

for i in flavours:
    if i == "out of stock":
        continue
    if i == "discontinued":
        break
    print(f"{i} item found")
print(f"out side of loop")