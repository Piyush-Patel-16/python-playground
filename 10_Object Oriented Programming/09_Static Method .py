# Static Methods in Python.

# 1. Static method ek aisa method hota hai jo class se related hota hai, lekin na object (self) na class (cls) ko use karta hai.

# 2. Isko @staticmethod decorator se define karte hain.
# 3. Static method ko class ya object dono se call kar sakte hain.
# 4. Ye mostly utility ya helper functions ke liye use hota hai, jo class ke data ko directly access nahi karte.
# 5. Example:
#    class Chai:
#        @staticmethod
#        def greet():
#            print("Welcome to Chai Shop!")

class ChaiUtils:
    
    @staticmethod
    def Clean_Ingredients(text):
        return [i.strip() for i in text.split(",")]
    
    
raw = "water, milk , ginger, honey"
CLeaned = ChaiUtils.Clean_Ingredients(raw)
print(CLeaned)


class ChaiUtils2:
    
    def Clean_Ingredients(self, text):
        return [i.strip() for i in text.split(",")]
    
    
raw = "water, milk , ginger, honey"
obj = ChaiUtils2()
print(obj.Clean_Ingredients(raw))

# Second wali class (ChaiUtils2) mein Clean_Ingredients method ko normal tarike se define kiya hai,
# lekin usme self nahi diya gaya tha jo galat hai.
# Agar ye method class ke andar hai aur static method nahi hai,
# toh pehla argument self hona chahiye (jo object ko refer karta hai).
# Agar self nahi doge, toh object ke through method call karne par error aayega.
# Isliye, ya toh @staticmethod decorator lagao (self ki zarurat nahi), ya phir self use karo agar object ka method banana hai.


# Example 2:
class Maths:
    def __init__(self, num):
        self.num = num
        
    def addtonum(self, n):
        self.num = self.num + n 
        
    @staticmethod
    def add(a, b):
        return a + b
    
# Static method ko class ke naam se bhi call kar sakte hain
result = Maths.add(1, 2)
print(result)  # output: 3


a = Maths(5)
print(a.num)
a.addtonum(60)
print(a.num)
    
# Static method ko object ke through bhi call kar sakte hain
print(a.add(7, 3))
