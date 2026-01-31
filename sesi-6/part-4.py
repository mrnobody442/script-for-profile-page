class akunbank:
    def _init_(self, nama, saldo):
        self.nama = nama
        self._saldo = saldo


    def setsaldo(self, saldo):
      self.saldo = saldo

    def getsaldo(self):
      return self._saldo

akun1 = AkunBank("jilan", 5000)
print("nama akun", akun1.nama)
# print("saldo akun", akun1)
print("isi saldo: ", akun1.getsaldo())