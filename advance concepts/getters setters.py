class place:
    def __init__(self,name,speciality):
        self.name=name
        self.speciality=speciality

    def name_speciality(self):
       o= self.name.split(" ")
       s=self.speciality.split(" ")
       return o,s
    
    def new_name_speciality(self,name,speciality):
        o= self.name.split(" ")
        s= self.speciality.split(" ")
        self.name= f"{name} {o} {s}"
        return self.name
        
    
    
p=place("goa","beaches")

print(p.name_speciality())
print(p.name_speciality())
p.new_name_speciality("agra","taj mahal")
print(p.name_speciality)



