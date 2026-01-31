class Mobil:
    def _init_(self, merek, tahun):
        self.merek = merek
        self.tahun = tahun
    
    def info(self):
        print(f"Mobil {self.merek} tahun {self.tahun}")

mobil1 = Mobil("Toyota", 2021)
mobil2 = Mobil("Ford", 2024)

mobil1.info()
mobil2.info()