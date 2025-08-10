data = "ini adalah string"
print(data)
print(type(data))

# 1. cara mebuat string

'''
    1. dengan menggunakan single quote '...'
    2. dengan menggunakan double quote "..."
'''

data = 'Menggunakan single quote'
print(data)

data = "Menggunakan double quote"
print(data)

print('"Halo, apa kabar?"')
print("'Halo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. Menggunakan tanda \

# membuat tanda ' menjadi string
print('mari sholat jum\'at')
print('g\'day, isn\'t it?')

# backlash
print("C:\\Data Analisis\\iqdhan")

# tab
print("ucup\t\t\totong, semakin jauhan") #berjauhan

# backspace
print("ucup \botong") #berdekatan

# newline
print("baris pertama .\nbaris kedua.") #LF--> line feed -> unix, macos, linux
print("baris pertama .\rbaris kedua.") #CR--> carriage return -> commodore, acorn, lisp 
print("baris pertama .\r\nbaris kedua.") #CRLF--> line feed carriage return -> dipakai oleh windows

# contoh string
 ## string1 = " " --> hanya berisi spasi
 ## string2 = "\t\n" --> berisi tab dan newline
 ## string3 = "Halo" --> berisi karakter non spasi
 ## string4 = "" --> string kosong

# 3. String literal atau raw

# hati-hati
print('C:\new folder') #akan salah path nya

# menggunakan raw string
print(r'C:\new folder')

# multiline literal string
print("""
Nama : Iqdhan
Kelas : 3 SD
"""   
)

# multiline literal string dan raw
print(r"""
Nama : Iqdhan
Kelas : 3 SD\new normal #akan di anggap string
Website : www.iqdhan.com/newID
""")

# "operator dalam bentuk methods"

# - merubah cas dari string
# merubah semua ke upper case

salam = "bro!"
print("normal = " + salam)
salam = salam.upper()
print("upper = " + salam)

# merubah semua ke lower case
alay = "AKU KECE ABIZZZZ"
print("normal = " + alay)
alay = alay.lower()
print("lower = " + alay)

# merubah kata yang huruf depan lower menjadi upper
text = 'kelas iqdhan'.capitalize()
print(text)

# - pengecekan dengan menggunakan isx method
# contoh untuk pengecekan lower case
salam = "sist"
apakah_lower = salam.islower() #hasilnya boolean
print(salam + " is lower = " + str(apakah_lower))
apakah_upper = salam.isupper() #hasilnya boolean
print(salam + " is upper = " + str(apakah_upper))

# isalpha() <-- untuk mengecek semuanya huruf
salam = "sist"
apakah_alpha = salam.isalpha() #hasilnya boolean
print(salam + " is alpha = " + str(apakah_alpha))

# isalnum() <-- huruf dan angka
salam = "sist" #bisa huruf dan angka
apakah_alnum = salam.isalnum() 
print(salam + " is alnum = " + str(apakah_alnum))

# isdecimal() <-- angka saja
salam = "sist" #akan false jika nilai nya huruf
apakah_decimal = salam.isdecimal()
print(salam + " is decimal = " + str(apakah_decimal))

# isspace() <-- spasi, tab, newline \n
salam = "   "  # string hanya berisi spasi (akan True)
cek_spasi = salam.isspace()
print(salam + " is space = " + str(cek_spasi))  # Output: "    is space = True"

salam2 = "sist"  # string berisi huruf (akan False)
cek_spasi2 = salam2.isspace()
print(salam2 + " is space = " + str(cek_spasi2))  # Output: "sist is space = False"

salam3 = "\t\n"  # string berisi tab dan newline (akan True)
cek_spasi3 = salam3.isspace()
print(repr(salam3) + " is space = " + str(cek_spasi3))  # Output: "'\t\n' is space = True"


# istitle() <-- semua kata dimulai dengan huruf besar
judul = "It Is Okay Not To Be Orkay"
cek_judul = judul.istitle() # hasil boolean

print(judul + " is title =" + str(cek_judul))

# ngecek komponen startswith() endswith()
cek_start = "Iqdhan Tuhalla".startswith("Iqdhan")
print("end = " + str(cek_start))

cek_end = "Iqdhan Tuhallal".endswith("Tuhallal")
print("end = " + str(cek_end))

# penggabungan komponen join () split()
pisah = ['aku','sayang','kamu']
gabungan = ','.join(pisah)
print(pisah)
print(gabungan)

gabungan = ' '.join(pisah)
print(gabungan)

gabungan = ' ehm '.join(pisah)
print(gabungan)

gabungan = "akuehmsayangehmkamu"
print(gabungan.split('ehm'))

# alokasi karakter rjust(), ljust(), center()

kanan = "kanan".rjust(10)
print("'"+kanan+"'")

kiri = "kiri".ljust(10)
print("'"+kiri+"'")

tengah = "tengah".center(10,"-") 
print("'"+tengah+"'")

# kebalikannya -> strip()
tengah = tengah.strip("-") # menghilangkan tanda "-"
print("'"+tengah+"'")