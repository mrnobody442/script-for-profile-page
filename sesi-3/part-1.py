list_siswa = ["brian","ismi","riana","hafiz"]
print("isi list siswa: ", list_siswa)

list_siswa.append("artiko")
print("isi list setelah artiko ditambah: ", list_siswa)


list_siswa.insert(1, "kamilia")
print("isi list setelah kamilia ditambah: ", list_siswa)

list_siswa.remove("riana")
print("isi list setelah riana dihapus:", list_siswa)

list_siswa.pop(0)
print("isi list setelah bryan dihapus: ", list_siswa)

print("posisi 3 dari list: ",  list_siswa[3])

list_siswa[2] = "farid"
print("isi list setelah dirubah: ", list_siswa)

print("nama dari: ", list_siswa[2:4])

