# positonal arguments
def add(a,b):
    c=(a+b)
    return(c)

d=add(5,2)
print(d)

# default arguments
def multi(a,b,multiple=10):
    c=(a*b*multiple)
    return(c)

d= multi(4,2,)
print(d)

# keyword arguments
def sub(a,b,subtract=0):
    c=(a-b-subtract)
    return(c)

d= sub(4,2,)
print(d)

d1= sub(b=2,a=4)
