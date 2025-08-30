beverage_price_inr = {
    "Masala Chai": 40,
    "Green Tea": 60,
    "Lemon Tea": 80,
    "Black Coffee": 120,
    "Cold Coffee": 150,
    "Espresso": 100,
    "Cappuccino": 180,
    "Latte": 200,
    "Iced Tea": 90,
    "Hot Chocolate": 220
}


beverage_prices_converted = {item:{"USD":round(inr/80,2),"EUR":round(inr/90,2)} 
                             for item,inr 
                             in beverage_price_inr.items()}

print(beverage_prices_converted)