# Difference between class method (cls) and static method:

# 1. Class Method (@classmethod):
#    - Iska pehla argument hamesha cls hota hai, jo class ko refer karta hai.
#    - Ye method class ke attributes ya methods ko access aur modify kar sakta hai.
#    - Class method ko class ya object dono se call kar sakte hain.
#    - Mostly tab use hota hai jab class level ka data handle karna ho.

# 2. Static Method (@staticmethod):
#    - Iska koi fixed pehla argument nahi hota (na self, na cls).
#    - Ye method class ke data ko directly access nahi karta.
#    - Utility ya helper functions ke liye use hota hai.
#    - Class ya object dono se call kar sakte hain.

# Summary:
# - Class method class ke data ko handle karta hai (cls use karta hai).
# - Static method sirf logic run karta hai, bina class/object ke data ko touch kiye.



class ChaiOrder:
    def __init__(self,tea_type,sweetness,size):
        self.tea_type = tea_type
        self.sweeteness = sweetness
        self.size = size
        
    @classmethod
    def from_dict(cls, order_data):
        return cls(
            order_data['tea_type'],
            order_data['sweetness'],
            order_data['size'],
        )
        
    @classmethod
    def from_string(cls,order_string):
        tea_type,sweetness,size = order_string.split("-")
        return cls(tea_type,sweetness,size)
    


class ChaiUtils:
    @staticmethod
    def is_valid_size(size):
        return size in ["Small","Medium","Large"]
    
    
print(ChaiUtils.is_valid_size("Medium"))
    
    
        
order_1 = ChaiOrder.from_dict({"tea_type":"Masla",
                               "sweetness":"medium",
                               "size":"small"})

order_2 = ChaiOrder.from_string("Ginger-low-small")

order_3 = ChaiOrder("Latte","Low","Large")

print(order_1.__dict__)
print(order_2.__dict__)
print(order_3.__dict__)


# --- Program Working Hinglish Mein ---

# 1. ChaiOrder class ek chai order ka template hai. Isme tea_type, sweetness, aur size store hota hai.
#    - __init__ method se object banate waqt ye values set hoti hain.

# 2. @classmethod from_dict:
#    - Ye method ek dictionary se ChaiOrder ka object banata hai.
#    - cls ka use hota hai, jo class ko refer karta hai.
#    - Dictionary ke values ko leke ek naya object return karta hai.

# 3. @classmethod from_string:
#    - Ye method ek string (jaise "Ginger-low-small") ko split karke ChaiOrder ka object banata hai.
#    - cls ka use hota hai, aur split se values nikal ke object bana deta hai.

# 4. ChaiUtils class mein @staticmethod is_valid_size:
#    - Ye method check karta hai ki size valid hai ya nahi (Small, Medium, Large).
#    - Static method hai, toh na self na cls use hota hai.
#    - Utility function ki tarah kaam karta hai.

# 5. print(ChaiUtils.is_valid_size("Medium")):
#    - Ye check karta hai ki "Medium" valid size hai ya nahi.

# 6. order_1, order_2, order_3:
#    - order_1: Dictionary se object bana (from_dict).
#    - order_2: String se object bana (from_string).
#    - order_3: Direct values se object bana.

# 7. print(order_1.__dict__), print(order_2.__dict__), print(order_3.__dict__):
#    - __dict__ ek special (dunder) attribute hai jo object ke saare data ko dictionary form mein dikhata hai.
#    - Isse pata chalta hai ki object ke andar kaunse attributes aur unki values hain.
#    - Debugging ya object ka data dekhne ke liye use hota hai.

# --- Summary ---
# - Class method se object banane ke alag-alag tareeke dikhaye gaye hain (dict, string).
# - Static method se utility function dikhaya gaya hai.
# - __dict__ se object ka pura data easily dekh sakte hain.