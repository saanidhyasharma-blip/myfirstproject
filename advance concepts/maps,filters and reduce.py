# maps 
# numbers=[12,34,31,44,55]

# def square(x):
#     return x*x

# new=  list(map(square,numbers)) 
# print(new)

#filters
# def is_greater_than_9(x):
#     if x>9:
#         return True
#     else:
#         return False

# a=[1,2,3,4,5,76,44,6,76,43,534]    
# new=list(filter(is_greater_than_9,a))
# print(new)

# reduce
from functools import reduce 
numbers=[2,1,3,4,5,]

def sum(a,b):
    return a+b

new=reduce(sum,numbers)
print(new)


