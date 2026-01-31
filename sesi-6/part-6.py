#polymorphism

class Vehicle:
    def __init__(self, brand, model):
      self.brand = brand
      self.__model = model

    def get_model(self):
       return self.__model
    
    def set_model(self, model):
       self.__model = model

    def mengemudi(self):
       print("mengemudi kendaraan..")

class car(Vehicle):
    def __init__(self, brand, model, doors):
      super().__init__(brand, model)
      self.doors = doors

    def mengemudi(self):
      print(f"{self.brand} {self.get_model()} dengan {self.doors} pintu sedang melaju dijalan")


kendaraan1 = Vehicle("tesla", "model x")
car1 = car("toyota", "corolla", 4)
kendaraan1.mengemudi()
car1.mengemudi()