#                            EXAMPLE 1
# n1=int(input("enter a no:"))
# n2=int(input("enter a no:"))

# print(f"the sum of two no.s is:{n1+n2}")
# print(f"the product of two no.s is:{n1*n2}")

#                            EXAMPLE 2
# dist=450
# speed_is=int(input("enter the average you are travelling with:"))
# time_taken=dist/speed_is
# print(f"the time taken to cover the distance is:{time_taken}") 

#                            EXAMPLE 3
# p_amt=float(input("enter the amount of loan take :"))
# rate=float(input("enter the rate on which the loan was given :"))
# time=5
# simple_intrest=(p_amt*rate*time)/100
# pay_amt=simple_intrest+p_amt

# print(f"the net amount to pay back is:{pay_amt}")


#                            EXAMPLE 4
# time_min=int(input("enter the mins to be converted into hours:"))
# hours=time_min//60
# mins=time_min%60
# print(f"the in form of hours and mins :{hours}:{mins}")


#                           EXAMPLE 5
# n1=input('enetr a number and get its double:')
# print(n1*2)
# n1=int(n1)
# print(f"the double of the entered no is:{n1*2}")


#                          EXAMPLE 6
# p_amt=float(input("enter the amount taken from the bank:"))
# rate=float(input("enter the rate at which the loan was taken:"))
# time=25
# simple_int=(p_amt*rate*time)/100
# pay_amount= p_amt+simple_int
# print(f'total amount to pay is :{pay_amount}')



#                         EXAMPLE 7
# print(f"23 > 25 : {23 > 25}")
# print(f"23 < 25 : {23 < 25}")
# print(f"23 <= 23 : {23 <= 23}")
# print(f"23 - 2.5 * 4 : {23 - 2.5>5 * 4}")
# print(f"23 == 25 : {23 == 25}")
# print(f"23 != 25 : {23 != 25}")


#                        EXAMPLE 8
# print(f"not true<25:{not True}")
# print(f"10<25 and 5>6:{10<25 and 5>6}")
# print(f"10<25 or 5>6:{10<25 or 5>6}")


#   EXAMPLE 9
# a=6
# a=6+5
# print(a)

# a=6
# a+=5
# print(a)


#  EXAMPLE 10
# print(f'is string in substring:{"string" in "substring"}')
# print(f'is string not in in substring:{"string" not in "substring"}')

#EXAMPLE 11
# name=input("enter your name:")
# print(f"Welcome {name}")

#EXAMPLE 12
# num1=float(input("enter the no:"))
# num2=float(input("enter the no:"))

# result= num1 + num2
# print(f"the sum of two no's is:{result}")

# EXAMPLE 13
# num1=int(input("enter the no:"))
# num2=int(input("enter the no:"))

# result= num1-num2
# print(f"the subtraction of two no's:{result}")


# EXAMPLE 14
# a=eval("15+10")
# print(a)


# EXAMPLE 15

# def func():
#     print("main toh papa hu is duniya ka papa ---> JACK THE GOAT")
    
# func()


# EXAMPLE 16
# def triangle():
#     print("*")
#     print("**")
#     print("***")
#     print("****")
    
# triangle()


# EXAMPLE 17

# def areaRectangle(lenght,breadth):
#     area=lenght*breadth
#     print(f"the area of recatngle is :{area}")
    
# areaRectangle(60.56484,90.84465)


#EXAMPLE 18

# print(4+5)  first it will evaluate it then print the evaluated result == 9


#EXAMPLE 19 celcius to fahrenheit

# cels=float(input("enter temp in celcius:"))
# print(f"temprature in celcius is :{cels}")
# f=cels*9/5+32
# print(f"temprature in fahrenheit is:{f}")



#           UNSOLVED QUESTION AND CASEDBASED QUESTION

# (1)
# print(20+(-10)<12)
# print(not(num3>24))
# (6.25>num1) and (6.25<num2)
# ('middle'>'first') and ('middle'<'last')
# stationery==[]

#(2)
# cost_prc=float(input("enter the price of one pencil:"))
# qty=float(input("enter the quantity of pencil to buy :"))

# total_cost= cost_prc*qty

# print(f"The total cost is :{total_cost}")


#(3)
# name=input("enter your name:")
# age=int(input("enter your age:"))
# year=int(input("enter the current year:"))

# add=100-age

# year_they_will_turn_100 = year+add

# print(f"The year {name} you are going to turn 100 is {year_they_will_turn_100}")


#(4)
# a = int(input("enter the value:"))
# b = int(input("enter the value:"))

# print(f"The values before swapping:{a,b}")

# c=a
# a=b
# b=c

# print(f"The values after swapping :{a,b}")


#(5)
# a = int(input('enter the value:'))
# b = int(input(" enter the value:"))

# print(f"the values before swapping: {a,b} ")

# a=a+b
# b=a-b
# a=a-b

# print(f"the values after swapping:{a,b}")


#(6)
# def areatriangle(height,base):
    
#     area=(height*base)/2
    
#     print(f"the area of triangle is:{area}")

#(7)
# age = int(input("Enter your age:"))

# if age >=18:
#     print("You are eligible to vote")
    
# else:
#     print(f"{age} is less than 18")
    

#(8)
# Grade = input("Enter the grade of person:").lower()

# if Grade == 'a':
#     print('well done!!')

# else:
#     print("work harder")

#(9)
# hourly_pay = int(input("Enter pay per hour:"))
# hour_per_week = int(input("Enter weekly working hours:"))

# weekly_pay = (hour_per_week*hourly_pay)

# if weekly_pay > 400 :
#     print("Can afford to live alone.")
# else:
#     print("Can't afford to live alone.")
    
    
#(10)
# no = int(input("Enter the no :"))
# if no > 0:
#     print(f"Absolute value is :{no}")
# else:
#     print(f"Absolute value is :{-no}")    
    

#(11)
# num = int(input("Enter the numerator:"))
# den = int(input("Enter the denominator:"))

# if num % den == 0:
#     print(f"{num} is divisible by {den}")
    
# else:
#     print(f"{num} is not is divisible by {den}")

#(12)
# grade = float(input("Enter your percentage:"))

# if grade >=91:
#     print("A")
# elif grade >=81:
#     print("B")
# elif grade >=71:
#     print("C")
# elif grade >=33:
#     print("D")
# else :
#     print("F")

#(13)
# salary = float(input("Enter your monthly salary:"))

# if salary >= 12_00_000:
#     print("Will have to pay tax.")
#     print(f"Payable tax is {salary*0.3}")

# else:
#     print("No tax need to be paid")


#(14)
# no1 = float(input("Enter the no:"))
# no2 = float(input("Enter the no:"))
# no3 = float(input("Enter the no:"))
 
# print("no.s in decending order are as:")

# if no1==no2==no3:
#     print(f"All no are equal")
    
# elif no1>no2 and no2>no3:
#     print(f"no1:{no1}, no2:{no2}, no3{no3}")
    
# elif no1>no3 and no3>no2:
#     print(f"no1{no1}, no3:{no3}, no2:{no2}")
    
# elif no3>no2 and no2>no1:
#     print(f"no3:{no3}, no2:{no2}, no1:{no1}")
    
# elif no3>no1 and no1>no2:
#     print(f"no3:{no3}, no1{no1}, no2{no2}")
    
# elif  no2>no1 and no1>no3:
#     print(f"no2:{no2}, no1:{no1}, no3{no3}")
    
# else:
#     print(f'no2:{no2}, no3:{no3}, no1:{no1}')


#(15)
# no = float(input("Enter the no:"))

# if no >= 0:
#     if no==0:
#         print("number is zero")
#     else:
#         print("no is positive")
# else:
#     print("number is negative")


#(16)
# print("1.Area of circle")
# print("2.Circumfernce of circle")

# ch = int(input("Enter your choice:"))

# if ch == 1:
#     r = float(input("Enter the raidus of circle:"))
#     print(f"Area of circle :{3.14*r*r} ")
# if ch == 2:
#     r = float(input("Enter the radius of circle:"))
#     print(f"Circumference of circle :{2*3.14*r}")

    
#(17)
# for number in "1234":
#     print(f"welcome {number} times")
    
    
#(18)
# for nikamma in "GOA":
#     print(nikamma)
# else:
#     print("Out of the loop")


#(19)
# num = 3
# for i in range(1,11):
#     print(f"{num} x {i} = {3*i}")    
    
    
#(20)
# num = int(input("Enter the no of factorial you want to calculate:"))    

# fact = 1

# for i in range(num):
#     fact = fact*(i+1)
# print(f"The factorial no {num} is {fact} ")



# num = int(input("Enter the no of which you want to calculate the factorial of:"))

# fact = 1

# for i in range(num):
#     fact = fact*(i+1)
# print(f"The factorial of {num} is {fact}")    


#(21)
# for n in range(10):
#     print(f"5 x {n} = {5*n}")

    
#(22)
# num = int(input("Enter the no:"))
# n = int(input("Enter the no:"))
# series = 0
# for i in range(n+1):
#     series = num**(i)
#     series = series+series
    
# print(f"the sum of series:{series}")

#(23)
# counter = 0
# while counter <= 3:
#     print(f"conunter count:{counter}")
#     counter = counter + 1

#(24)   Infinite loop 
# var = 1
# while var == 1:
#     num = int(input("Enter a number:"))
#     print(f"You entered:{num}")
# print("Good bye")

#-----------------------------------------------------------------------------------------------------------
#(25)-----------------------NESTED LOOPS IMPORTANT CONPECT--------------------------------------------------
#-----------------------------------------------------------------------------------------------------------

# i = 2
# while i >= 0:
#     j = 2
#     while j >= 0:
#         print(2,end="")
#         j = j-1
#     print ()
#     i = i-1

#-----------------------------------------------------------------------------------------------------------
#(26)----------------------NESTED LOOPS IMPORTANT CONCEPT---------------------------------------------------
#-----------------------------------------------------------------------------------------------------------

# for i in range(1,4):
#     for j in range(1,i+1):
#         print(j,end='')
#     print()
        
        
#(27)
# for val in "string":
#     if val == "i":
#         break
#     print(val)
# print("Over")


#(28)
# num = 0
# for num in range(10):
#     num = num + 1
#     if num == 5:
#         break
#     print(f"num has value: {num}")
# print("Encountered break! Out of loop")

#(29)
# for val in "string":
#     if val == "i":
#         break
#     print(val)
# print("Encountered break !!. Bye")

#(30)
# for i in "string ki maa ki aankh":
#     if i == "a":
#         continue
#     print(i)
# print("Over")

#(31)
# sequence = ["P","A","S","S"]
# for i in sequence:
#     if i == "A":
#         continue
#     print(i)
# print("Over")

#(32)
# if True:
#     print(101)
# else:
#     print(202)
    
#(33)
# if A>B or A<C:

#(34)
# name = "Aman"
# age = 25
# eligible = "yes eligible" if age > 18 and age <35 else "not eligible"
# print(eligible) 

#(35)
# place = "Delhi" or "Goa" and not "jaipur" 
# (Place  == "Delhi" or Place == "Goa") and Place != "Jaipur"

#(36)
# a,b = 1,1

# print(id(a))

# print(id(b))

# b=b+a
# print(id(b))

# print(id(a))


#(37)
# convert this into for loop

# x = 5
# while (x<10):
#     print(x+10)
#     x+=2
    
# x = 5   
# for i in range(3):
#     print(x+10)
#     x+=2

#(38)
# covert the following into for loop

# a = 1
# b = 20
# sum = 0
# while a < b:
#     x = int(input("Enter the number:"))
#     sum+=x
#     a = a+2
# print(f"sum = {sum}")

# a = 1
# for i in range(10):
#     x = int(input("Enter the number:"))
#     sum+=x
#     a = a+2
# print(f"sum is {sum}")

#(39)

#convert the following into while loop

# for k in range(10,20,5):
#     print(k)
    
# a = 10
# while a < 20:
#     print(a)
#     a+=5
    
#(40)  
  
# max = 1
# for a in range(1,11):
#     D = int(input('Enter data:'))
#     if max<D:
#         max=D
#     print("Maximum=",max)
    
# max = 1
# a = 1
# while a<11:
#     D = int(input("Enter data:"))
#     if max<D:
#         max=D
#     print("Maximum=",max)
#     a=a+1

#(41)
# x = 3
# if x>2 or x<5 and x==6:
#     print("ok")
# else:
#     print("no output")
   
#(42)

# x,y = 2,4
# if (x+y==10):
#     print("True")
# else:
#     print("False")
    
#(43) 

# x = 10
# y = 0
# while x>y:
#     x = x-4
#     y+=4
#     print(x,end="")   

#(44)

# i = 0
# while i < 10:
#     i = i + 1
#     print(i)
#     if i == 5:
#         break
# print(i,end="")
    
    
#(45)


# x = 2
# y = 3
# for i in range(y*2-x):
#     print(i,end="")
    
#(46)


# for z in range(-100,200,100):
#     print("*",z,end="")

#(47)


# for z in range(-100,100,100):
#     print(z,end='')

#(48)


# a = int(input("Enter a integer:"))
# b = int(input("Enter a integer:"))

# if a <= 0:
#     b = b + 1
# else:
#     a = a + 1
# if a>0 and b>0:
#     print("W")
# elif a>0:
#     print("X") 
# if b > 0:
#     print("Y")
# else:
#     print("Z")   

#(49)


# x = 0
# z = 1

# for i in range(1,3):
#     for j in range(1,i):
#         z = i+j-1
#         if (z%2==0):
#             x=x+z
#         elif (z%3==0):
#             x=x+z-2
# print(f'x={x}')


#(50)


# year = int(input("Enter 4-digit year:"))

# if year%100==0:
#     if(year%400==0):
#         print("Leap year")
        
# elif(year%4==0):
#     print("Leap year")
# else:
#     print("Not a leap year")
    
#(51)


# x = 1
# if x>3:
#     if x>4:
#         print("a")
#     else:
#         print("b")
# elif x<2:
#     if(x != 0):
#         print('c')
# print("d")
  
  
#(52)


# Data = ["P",20,"R",10,"S",30]
# Times = 0
# Alpha = ""
# Add = 0
# for c in range(1,6,2):
#     Times=Times+c
#     Alpha=Alpha+Data[c-1]+"@"
#     Add=Add+Data[c]
# print("Times",Add,Alpha)

#(53)


# s = 0
# no = int(input("Enter the limit:"))
# for i in range(no+1):
#     if i%2==0:
#         s = s+i
# print(f"Sum of all the even no in limit :{s}")


#(54)


# a = int(input('Enter the number:'))
# b = int(input('Enter the number:'))
# op = (input('Enter the operator:'))


# if op=="+":
#     print(f"Sum:{a+b}")
# elif op=="-":
#     print(f"Substraction:{a-b}")
# elif op=="*":
#     print(f'Multiplication:{a*b}')
# elif op=="/":
#     print(f"Division:{a/b}")
# elif op=="%":
#     print(f"Reamainder:{a%b}")
# elif op=="//":
#     print(f"Floor division:{a//b}")
# elif op=="**":
#     print(f"Exponential:{a**b}")
# else:
#     print("Invaid option")


#(55)
# from math import pi

# while True:
#     print("1.Area of Circle:")
#     print("2.Area of Rectangle:")
#     print("3.Circumference of Circle:")
#     print("4.Area of square:")
#     print("5.To exit ")
#     ch = int(input("Enter the choice from above :"))

#     if ch==1:
#         radius = int(input("Enter the radius of circle:"))
#         area_of_circle = pi*radius**2
#         print(f"area of circle:{area_of_circle}")
        
#     elif ch==2:
#         lenght = int(input("Enter the lenght of rectangle:"))
#         breaht = int(input("Enter the breaht of reactangle:"))
#         print(f"area of rectangle:{lenght*breaht}")
        
#     elif ch==3:
#         radius = int(input("Enter the radius:"))
#         circumference = 2*pi*radius
#         print(f"The circumfrence of circle :{circumference}")
        
#     elif ch==4:
#         side = int(input("Enter the side of square:"))
#         area = side*4
#         print(f"The area of square :{area}")
        
#     elif ch==5:
#         print("Exsiting the system")
#         break


#(56)


# while True:
#     print("Enter a character to check whether it is a vowel or not")
#     print("Enter break to exit")
    
#     ch = input("Enter a character:").lower()
#     if ch == "a":
#         print("It is a vowel.")
#     elif ch == "e":
#         print("It is a vowel.")
#     elif ch == "i":
#         print("It is a vowel.")
#     elif ch == "o":
#         print("It is a vowel.")
#     elif ch == "u":
#         print("It is a vowel.")
#     elif ch == "break":
#         break
#     else:
#         print("Not a vowel.")


#(57)

# ch = int(input("Enter a number to it's table : "))
# for i in range(1,11):
#     print(f"{ch} x {i} = {ch*i}")
    
    
#------------------------------------------------------------------------------------------------------------------------------------------    
#(58)-------------------------------------------------------------------IMPORTANT SEE IT---------------------------------------------------
#------------------------------------------------------------------------------------------------------------------------------------------

# ch = int ( input ("Enter a number to check if it's a prime no or not : "))
 
# for i in range(2,ch//2+1):
#     if ch % i == 0:
#         print("It is not a prime no.")
#         break
# else:
#     print("It is a prime no.")

#----------------------------------------------------------------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------------------------------------------------------

#(59)


    
        

        
             
        