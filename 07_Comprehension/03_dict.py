tea_price_inr = {
    "masala chai": 40,
    "Green Tea":50,
    "Lemon Tea":200
}

tea_price_usd = {item:price/80 for item,price in tea_price_inr.items() }
print(tea_price_usd)