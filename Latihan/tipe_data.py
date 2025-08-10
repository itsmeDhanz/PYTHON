#TIPE_DATA
#a = 10 maka a adalah variabel dengan nilai 10

#tipe data: Angka satuan (integer)
data_integer = 10 #tidak perlu memakai 'int'
#print("data : ", data_integer,", bertipe :", type(data_integer))
print("data : ", data_integer)
print("- bertipe : ", type(data_integer)) #ini juga bisa dan enak di lihat

#tipe data : angka dengan koma (float)
data_float = 1.5
#print("data : ", data_float,", bertipe :", type(data_float))
print("data : ", data_float)
print("- bertipe : ", type(data_float))

#tipe data : kumpulan karakter (string)
data_string = "iqdhan"
#print("data : ", data_string,", bertipe :", type(data_string))
print("data : ", data_string)
print("- bertipe : ", type(data_string))

#tipe data : biner true/false  (boolean)
data_bool = True #nilainya bisa True bisa False
#print("data : ", data_bool,", bertipe :", type(data_bool))
print("data : ", data_bool)
print("- bertipe : ", type(data_bool))

##TIPE_DATA_KHUSUS

#bilangan kompleks
data_complex = complex(5,6)
#print("data : ", data_complex,", bertipe :", type(data_complex))
print("data : ", data_complex)
print("- bertipe : ", type(data_complex))

#tipe data dari bahasa C
#persyaratan harus mengimpor package dari C
from ctypes import c_double #ada c_char, c_long, dan c_ulong
data_c_double = c_double(10.5)
print("data : ", data_c_double)
print("- bertipe : ", type(data_c_double))
