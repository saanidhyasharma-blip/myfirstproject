class cars:
    def __init__(self,brand,color,series):
        self.brand=brand
        self.color=color
        self.series=series

    def get_info(self):
        print(f"the {self.color} {self.brand} {self.series} is so beautiful")
                
c1=cars("BMW","carbon black","m5")
c1.get_info()

