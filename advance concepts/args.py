'''
def sub(*args):
    total=0
    for items in args:
        total-=items
    return total
print(sub(23,43,11))
'''
''''
def my_pokedex(*args):
    print(type (args))
    for args in args:
        print(args)
my_pokedex("charizard",100)
'''

'''
def my_pokedex(*args):
    return list(args)
print(my_pokedex("charizard",100,5.6))
'''