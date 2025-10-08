a = float(input("Masukkan Angka pertama : "))
b = float(input("Masukkan Angka kedua : "))
c = float(input("Masukkan Angka ketiga : "))

if a > b and a > c:
    largest = a
elif b > a and b > c:
    largest = b
elif c > a and c > b:
    largest = c
else:
    largest = print("Tidak ada Angka terbesar")

print("Angka terbesar adalah : ", largest)