'''
def decorator(func):
    def wrapper():
        print("whats that pokemon")
        func()
        print("its pikachu")
    return wrapper
    
@decorator
def pokemon():
    print("pikachu")

pokemon()

'''
def repeat(n):
    def decorator(func):
       def wrapper(a):
           for i in range(n):
               print (func(a))
       return wrapper
    return decorator

@repeat(3)
def color(name):
    return (f"The color is {name}.")

color("yellow")
    
           
