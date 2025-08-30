a=10
b=5

def add():
    sum=a+b
    print(f"sum is:{sum}")
    
add()

def sub():
    if a>b:
        sub= a-b
        print(f"sub is :{sub}")
    else:
        sub=b-a
        print(f"sub is :{sub}")
        
sub()


def multi():
    multi=a*b
    print(f"multiplication is:{multi}")
    
multi()


def div():
    if a>b:
        div=a/b
        print(f"div is :{div}")
    else:
        div=b/a
        print(f"div is :{div}")
        
div()


def floor_div():
     if a>b:
        div=a//b
        print(f"floor div is :{div}")
     else:
        div=b//a
        print(f"floor div is :{div}")
        
floor_div()


def remain():
    if a>b:
        div=a%b
        print(f"remainder is :{div}")
    else:
        div=b%a
        print(f"remiander is :{div}")
        
remain()

        
        

    