class bikes:
    def __init__(self,brand,top_speed,name,price):
        self.price=price
        self.brand=brand
        self.top_speed=top_speed
        self.name=name

    def get_info(self):
        print (f"The {self.brand},{self.name} goes upto {self.top_speed} thats so cool in that {self.price}.")

b1=bikes("pulsar","170kph","NS400","250000")
b2=bikes("yamaha","155kmph","R15","275000")
b1.get_info()      
b2.get_info()      
   