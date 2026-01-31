kontak_telepon = {
    "brian": 345,
    "trisno": 346,
    "hafiz": 347
}

print("isi dari dict: ", kontak_telepon)

kontak_telepon ["kamilia"] = 348
print("isi dari dict setelah ditambah: ", kontak_telepon)

print("no telpon hafiz: ", kontak_telepon["hafiz"])

kontak_telepon["brian"] = 343
print("no bryan setelah di update: ", kontak_telepon)

kontak_telepon.pop("hafiz")

del kontak_telepon["kamilia"]
print("dict akhir: ", kontak_telepon)

print("values dari dict: ", kontak_telepon.values())

print("keys dari dict: ", kontak_telepon.keys())

print("items dari dict: ", kontak_telepon.items())    