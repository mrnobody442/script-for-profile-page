# inheritance

class Hewan:
    def _init_(self, nama):
        self.nama = nama
    
    def suara(self):
        print("hewan mengeluarkan suara...")

class Kucing(Hewan):
    def suara(self):
        print("meow_meow..")
    
class Anjing(Hewan):
    def suara(self):
        print("guk-guk..")

kucing1 = Kucing("mimi")
kucing1.suara()

dug = Anjing("doggg")
dug.suara()