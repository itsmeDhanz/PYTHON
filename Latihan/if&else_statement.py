# If dan Else Statement

# 1. if nya
# 2. kondisinya
# 3. aksinya


# program sebelumnya
# if kondisi: aksi
# program selanjutnya

# 1. program if inline
# if nama=="iqdhan" : print("Kamu Ganteng abieeez!!!!")
# print(f"Terima kasih {nama}")

# 2. program if indentation

nama = input("Siapa nama anda: ").lower()  # input nama, otomatis lowercase agar seragam

if nama == "iqdhan":
    print("Kamu ganteng abieeeez!")
    print("Kamu juga keren banget!")
    print(f"Terima kasih telah berkomunikasi dengan saya {nama}")
    print("Hai Iqdhannnn, tetap semangat yaa katanya mau sukses")
    print("Buktikan ke mereka yang meragukanmu, Iqdhan")
    print("Semangat Iqdhan! 💪")
else:
    print(f"Halo {nama}, sepertinya kamu bukan Iqdhan.")
    print("Tapi tetap semangat yaa, setiap orang punya keistimewaan masing-masing! ✨")
    print("Terima kasih sudah mencoba program ini. Sampai jumpa! 👋")


# ELIF = else if statement

nama = input("Nama kamyu siapa? ")

if nama == "ucup": # kondisi 1
	print("Hai ganteeeeng beuds!") # aksi true 1
elif nama == "otong": # kondisi 2
	print("Hai si kece bangeeeets!!") # aksi true 2
elif nama == "mario": # kondisi 3
	print("Hai humooooreeeesh!") # aksi true 3
else:
	print("au ah gak kenal!!!") # aksi false

print("ini adalah akhir dari program")