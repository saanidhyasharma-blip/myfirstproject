class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __sub__(self,p):
            return point((self.x-p.x),(self.y-p.y))
    
    def __str__(self):
         return f"x is {self.x} and y is {self.y}."
    
p1= point(5,6)
p2= point(2,6)
p=p1-p2
print(p)    

