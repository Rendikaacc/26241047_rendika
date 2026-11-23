# Minta pengguna memasukkan dua digit
a = int(input("Digit A: "))
b = int(input("Digit B: "))

# Buat dua kondisi
kondisi1 = a >= 5
kondisi2 = b >= 5

# Tampilkan nilai kondisi
print("Kondisi 1:", kondisi1)
print("Kondisi 2:", kondisi2)

# Tampilkan hasil operator logika
print("NOT:", not kondisi1)
print("AND:", kondisi1 and kondisi2)
print("OR :", kondisi1 or kondisi2)
# OR = Benar jika minimal satu kondisi Benar
# XOR = Benar hanya jika keduanya berbeda, jadi saat keduanya True, XOR jadi False
print("XOR:", kondisi1 ^ kondisi2)
