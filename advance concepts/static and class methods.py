class animals:  
    species="mamals"
    def __init__(self,name):
        self.name=name
    
    def name(self,name):
        print (f"this species is called {self.name}.") 
    
    @staticmethod
    def add(a,b):
        return a+b
       

     
    @classmethod 
    def set_species(cls,new_species):
        cls.species= new_species
    @classmethod
    def get_species(cls):
        return cls.species 
 

c= animals("tiger")
print(c.name)
print(c.species)
c.set_species("reptile")
print(c.species)
print(animals.add(5,4))