# Is code mein Object Oriented Programming ke do important concepts use hue hain:
# 1. Inheritance (virasat) - ek class doosri class ke features le sakti hai.
# 2. Composition (sanyojan) - ek class ke andar doosri class ka object use karna.

# --- BaseChai Class ---
# Ye class ek basic chai ka template hai. Jab bhi chai banani ho, is class ka object bana sakte hain.
class BaseChai:
    def __init__(self, type_):
        # Jab object banega, tab chai ka type set hoga (jaise 'Regular', 'Masala', etc.)
        self.type = type_

    def prepare(self):
        # Ye method batata hai ki chai ban rahi hai.
        print(f"Preparing {self.type} chai....")

# --- MasalaChai Class ---
# Ye class BaseChai se inherit karti hai, matlab isme BaseChai ke saare features aa jaate hain.
# Saath hi, isme ek extra method hai - add_spices(), jo masala chai ke liye spices add karta hai.
class MasalaChai(BaseChai):
    def add_spices(self):
        # Ye method batata hai ki masala chai mein kaunse masale daale ja rahe hain.
        print("Adding cardamom, ginger, cloves.")

# --- ChaiShop Class (Detailed Hinglish Explanation line-by-line) ---
class ChaiShop:
    
    # chai_cls ek class-level attribute hai jo decide karta hai kaunsi Chai class Chaishop use karega.
    # Hinglish:
    # - Ye attribute saare ChaiShop instances ke liye common hai (shared).
    # - Isme hum class (BaseChai, MasalaChai, etc.) ka reference rakhte hain, na ki instance.
    # - Fayda: agar koi subclass chai_cls ko override kare (jaise FancyChaiShop), toh __init__ waala code
    #   bina change kiye automatically nayi class ko instantiate karega.
    # - Is approach ko dependency injection ya configurable composition bhi keh sakte ho.
    
    chai_cls = BaseChai  # Default: BaseChai (agar koi override na kare toh yahi use hoga)
    
    

    def __init__(self):
        # Jab ChaiShop() ka object banta hai, yeh code chal raha hota hai.
        # self.chai_cls("Regular") matlab: jo class chai_cls point kar rahi hai, uska constructor call karo.
        # - Agar chai_cls = BaseChai, to BaseChai("Regular") chalega.
        # - Agar chai_cls = MasalaChai (kisi subclass ne override kiya), to MasalaChai("Regular") chalega.
        # Jo return hota hai woh ek instance hota hai — is instance ko hum shop ke andar store kar dete hain.
        # self.chai is the composed object: shop ke paas apna ek chai object hota hai (composition).
        # Practical meaning:
        # - Shop "has-a" Chai (has-a relation), shop khud chai ka internal logic nahi rakhta,
        #   balki chai object ko use karta hai.
        # - Har shop instance apna alag self.chai rakh sakta hai agar zarurat ho.
        self.chai = self.chai_cls("Regular")

    def serve(self):
        # Serve method do kaam karta hai: user ko message dikhana aur chai ko prepare karwana.
        # 1) print message:
        #    - f"Serving {self.chai.type} chai in the shop"
        #    - Yahan self.chai.type woh value hai jo chai object ke __init__ ne set ki (e.g. "Regular" ya "Masala").
        #    - Ye ek simple user-facing message hai — kya serve ho raha hai.
        # 2) delegate prepare:
        #    - self.chai.prepare() call karta hai; yeh chai object ka method hai.
        #    - Important: shop khud prepare() ka implementation nahi rakhta — woh chai object pe chhod deta hai.
        #    - Isse polymorphism milta hai: agar self.chai MasalaChai ki instance ho, toh MasalaChai.prepare()
        #      (agar override kiya gaya ho) chalega; agar BaseChai ho toh BaseChai.prepare() chalega.
        # Why this design?
        # - Separation of concerns: shop serve/orchestrate karta hai, chai object actual preparation logic rakhta hai.
        # - Flexibility: alag-alag chai types bina shop code change kiye add kiye ja sakte hain (bas chai_cls change karo).
        # - Testability: testing mein chai_cls ko mock class set karke shop behavior easily test kar sakte ho.
        print(f"Serving {self.chai.type} chai in the shop")
        self.chai.prepare()

# --- FancyChaiShop Class ---
# Ye class ChaiShop se inherit karti hai, lekin yahan chai_cls ko MasalaChai set kiya hai.
# Matlab, jab FancyChaiShop ka object banega, toh wo MasalaChai ka object banayega aur serve karega.
class FancyChaiShop(ChaiShop):
    chai_cls = MasalaChai

# --- Code Execution ---
# Ab hum objects banate hain aur methods call karte hain:

shop = ChaiShop()           # Ek normal chai shop ka object banaya
fancy = FancyChaiShop()     # Ek fancy chai shop ka object banaya (jo masala chai serve karegi)

shop.serve()                # Normal chai shop mein 'Regular' chai serve hoti hai
fancy.serve()               # Fancy chai shop mein 'Masala' chai serve hoti hai
fancy.chai.add_spices()     # Fancy chai shop ki chai mein masale add kiye jaate hain

# --- Detailed Hinglish Explanation ---
# 1. BaseChai ek basic chai banane ka template hai. Isme type set hota hai aur prepare method se chai banne ka message aata hai.
# 2. MasalaChai, BaseChai se inherit karti hai, toh uske saare features use kar sakti hai. Isme ek extra method hai - add_spices().
# 3. ChaiShop ek shop ka template hai, jisme ek chai object banaya jaata hai (composition). By default, ye BaseChai ka object banata hai.
# 4. FancyChaiShop, ChaiShop se inherit karti hai, lekin yahan chai_cls ko MasalaChai set kiya hai. Matlab, ab shop mein MasalaChai serve hogi.
# 5. Jab hum shop.serve() call karte hain, toh 'Regular' chai serve hoti hai. Jab fancy.serve() call karte hain, toh 'Masala' chai serve hoti hai.
# 6. fancy.chai.add_spices() se masala chai mein masale add karne ka message print hota hai.

# Is tarah se inheritance aur composition ka use karke code modular aur re-useable ban jaata hai.