ata_siswa = [{"nama":"Kekes","nilai":85}, 
              {"nama": "Riana", "nilai":75},
              {"nama": "Farid", "nilai":80},
              {"nama": "Brian", "nilai":90},
              {"nama": "Hafiz", "nilai":60}
              ]
def main():
    print("===Aplikasi pengelolaan nilai siswa===")
    print("1. tampilkan daftar nilai siswa")
    print("2. urutkan berdasarkan nilai")
    print("3. urutkan nerdasarkan nama")
    print("4. tambah data siswa baru")
    print("5. keluar")

    pilihan = input("pilih menu(1-5)")

    if pilihan == "1":
       tampil_nilai(data_siswa)
    elif pilihan == "2":
      hasil = bubble_sort_by_nilai(data_siswa)
      tampil_hasil(hasil)
    elif pilihan == "3":
       hasil= bubble_sort_by_nama(data_siswa)
       tampil_hasil(nilai)
    elif pilihan == "4"
      nama = input("masukkan nilai siswa: ")
      nilai = int(input("masukan nilai siswa: "))
      data_siswa.append({"nama" })
main()
    