"""
app sistem pengelolaan nilai siswa
1. list of dictionary
2. menggunakan algoritma bubble sort untuk mengurutkan data
3. membuat menu agar interaktif

fitur di app:
1. mengurutkan data berdasarkan nama(alphabet)
2. mengurutkan data berdasarkan nilai
3. tampilkan daftar nilai siswa
4. Tambah nilai siswa (optional)
5. fitur keluar
"""

# data siswa

data_siswa = [{"nama":"Kekes","nilai":85}, 
              {"nama": "Riana", "nilai":75},
              {"nama": "Farid", "nilai":80},
              {"nama": "Brian", "nilai":90},
              {"nama": "Hafiz", "nilai":60}
              ]

def tampil_nilai(datang_siswa):
    print("daftar  nilai siswa")
    for siswa in data_siswa:
        print(f"-{siswa["nama"]}: {siswa["nilai"]}")

