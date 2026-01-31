data_siswa = [{"nama":"Kekes","nilai":85}, 
              {"nama": "Riana", "nilai":75},
              {"nama": "Farid", "nilai":80},
              {"nama": "Brian", "nilai":90},
              {"nama": "Hafiz", "nilai":60}
              ]

def tampil_nilai(data_siswa):
    print("daftar  nilai siswa")
    for siswa in data_siswa:
        print(f"- {siswa["nama"]}: {siswa["nilai"]}")

def bubble_sort_by_nilai(data_siswa):
    n = len(data_siswa)
    for i in range(0, n - 1):
        for j in range(0, n - i - 1):
            if data_siswa[j]["nilai"] > data_siswa[j + 1]["nilai"]:
             data_siswa[j], data_siswa[j+1] = data_siswa[j+1], data_siswa[j]


def bubble_sort_by_nilai(data_siswa):
    n = len(data_siswa)
    for i in range(0, n - 1):
        for j in range(0, n - i - 1):
            if data_siswa[j]["nilai"] > data_siswa[j + 1]["nilai"]:
             data_siswa[j], data_siswa[j+1] = data_siswa[j+1], data_siswa[j] 

    return data_siswa