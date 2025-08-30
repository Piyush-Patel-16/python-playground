daily_sales = [5,10,12,7,3,8,9,15]

sales_over_5 = sum((i for i in daily_sales if i > 5))

print(sales_over_5)

# print(sales_over_5) kuch print nahi
# karta balki python ye batata hai ki sales_over_5 jo ek 
# generator object hai uski memory location kahan hai ya kya hai

# generator ek ek karke values

# Generator ek lazy iterator hota hai
# — ye ek baar mein ek hi value generate karta hai,
# aur jab wo value consume ho jaati hai,
# tab next value ko generate karta hai.
# Is process mein memory bar-bar reuse hoti hai, 
# isliye ye zyada memory efficient hota hai 
# as compared to list comprehension.

