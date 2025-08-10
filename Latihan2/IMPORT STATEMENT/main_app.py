# import

# fungsinya adalah untuk mengambil program dari file external .py

# 1. menyambung program dari external
import program_print
import program_iqdhan

# 2. import dengan data
import variabel
import iqdhan

# data ada di namespace variable
print(variabel.data)
print(iqdhan.data)

# 3. import dengan fungsi
import matematika

hasil = matematika.tambah(4,5)
print(hasil)