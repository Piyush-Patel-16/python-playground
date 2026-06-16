# Method Resolution Order (MRO)

class A:
    label = "A: Base Class"
    
class B(A):
    label = "B: Masala Blend"
    
class C(A):
    label = "C: Herbal Blend"
    
class D(C,B):
    pass

# Agar ek class (jaise D) ek se zyada classes inherit karti hai (jaise C aur B),
# aur un sab mein same naam ka method ya attribute hai,
# toh sabse pehle jis class ko inherit kiya gaya hai (yahan C), uska method/attribute sabse pehle use hoga.
# Matlab, order important hai: pehle wali class ka method/attribute pehle milega.

cup = D()

print(cup.label)
print(D.__mro__)

# Ye line D class ka Method Resolution Order print karti hai.
# MRO batata hai ki jab Python ko koi method ya attribute chahiye,
# toh wo kis order mein classes ko check karega.
# Yahan pehle D, fir C, fir B, fir A, fir object class check hoti hai.
# Isse pata chalta hai ki agar same naam ka method/attribute ho,
# toh sabse pehle kaunsi class ka use hoga.