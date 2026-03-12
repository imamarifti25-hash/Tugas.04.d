angka = 150
hasil = ("Tidak lebih besar dari 100", "Lebih besar dari 100")[angka > 100]
print(hasil)

angka2 = 50
hasil2 = ("Tidak lebih besar dari 100", "Lebih besar dari 100")[angka2 > 100]
print(hasil2)

nilai_ujian = int(input("isi nilai:"))
status = ("Tidak Lulus", "Lulus")[nilai_ujian > 70]
print(status)

nilai_ujian2 = int(input("isi nilai:"))
status2 = ("Tidak Lulus", "Lulus")[nilai_ujian2 > 70]
print(status2)

print()
print("==========================================")
print()

angka = 150
hasil = "Lebih besar dari 100" if angka > 100 else "Tidak lebih besar dari 100"
print(hasil)

angka2 = 50
hasil2 = "Lebih besar dari 100" if angka2 > 100 else "Tidak lebih besar dari 100"
print(hasil2)

nilai_ujian = int(input("isi nilai"))
status = "Lulus" if nilai_ujian > 70 else "Tidak Lulus"
print(status)

nilai_ujian2 = int(input("isi nilai"))
status2 = "Lulus" if nilai_ujian2 > 70 else "Tidak Lulus"