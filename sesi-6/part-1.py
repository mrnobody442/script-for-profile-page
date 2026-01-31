"""
object-oriented programming(oop)
apa itu oop?
pendekatan pemograman yang berfokus pada objek,
bukan hanya urutan langkah (procedur)

analogi di dunia nyata:
class adalah blueprint/cetakan
design rumah
lalu objek adalah rumah nyata yang dibangun dari cetakan tersebut

konsep class = blueprint atau cetakan dari objek
konsep objek = instansi nyata dari sebuah class/object
konsep attribut = data milik objek
method = fungsi yang dimiliki oleh class/object

contoh nyata dalam kehidupan:
class: mobil
 - attribut: warna, merek, tahun
 - method: jalan(), berhenti(), klakson()
object: siswa
 - attribut: nama, nim, jurusan
 - method: perkenalan(), cek_nilai()
 object: siswa brian = siswa("brian", 887, "comp science)

 strukture class dasar di python:
 class NamaClass

 struktur class dasar python:
 class NamaClass:
    def _init_(seld, atribut1, atribut2):
     self.atribut1 = atribut1
     self.atribut2 = atribut2

    def method_sapa(self):
      print(f"halo, saya{self atribut1})
 """

class Siswa:
    def _init_(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def perkenalan(self):
        print(f"hello my name is{self.nama} dari jurusan {self.jurusan}")

siswa1 = Siswa("kekes", 886, "sistem informasi")
siswa2 = Siswa("farid", 885, "geologi")

siswa1.perkenalan()
siswa2.perkenalan()