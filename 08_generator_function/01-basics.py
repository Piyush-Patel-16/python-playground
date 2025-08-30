def serve_chai():
    
    yield "cup1 : Masala_chai"
    yield "cup2 : Elaichi_chai"
    yield "cup3 : Green_chai"
    
chai = serve_chai()

print(serve_chai()) 

# yahan gen serve_chai() 
# ne kya kiya hai woh usne saar data ek refrence ke liye ek 
# memory loction store kar liya hai


# for cup in serve_chai():
#     print(cup)

# print(next(serve_chai())) 
# print(next(serve_chai())) 
# print(next(serve_chai())) 

'''
upar likha hua code bar bar cup1:masala chai hi
return karega kyu ki hum bar bar naya generator object 
create kar de rahe hai aur jab ek generator object kar 
yield print hot hai tabhi mai next function doosre naye generator object 
ke saath use kar de rha hun isliye'''


''' correct way'''

chai = serve_chai()

print(next(chai))