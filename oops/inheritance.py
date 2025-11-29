class superhero:
    def __init__(self, name,power,weakness):
        self.name=name
        self.power=power
        self.weakness=weakness

    def get_info(self):
        print(f"The {self.name} is the most powerfull he have ablity to {self.power} but get weak infornt of {self.weakness}.")

class spiderman (superhero):
    def __init__(self):
      super().__init__ ("spiderman","webswing","emotional vulnerability")

s1=superhero("superman", "fly" ,"kryptonite")
s1.get_info()
a=spiderman()
a.get_info()

    