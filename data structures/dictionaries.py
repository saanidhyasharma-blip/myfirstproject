'''
pokemon={"name":"charmander","type":"fire","power":"200"}
pokemon["name"]="pikachu"
pokemon["weakness"]="water"

print(pokemon.keys())
print(pokemon.values())
'''
# dictionary comprehensions
table={i: 13*i for i in range (1,11)}
print(table)