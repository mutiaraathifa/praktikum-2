#BIODATA DIRI
nama=str(input              ("Masukkan Nama               :"))
nim=str(input               ("Masukkan NIM                :"))
kelompok=str(input          ("Masukkan Kelompok           :"))
Asisten_Pembimbing=str(input("Masukkan Asisten Pembimbing :"))
print(" ")
#TOTAL BELANJA
ABC =int(input("Masukkan 3 digit NIM sebelum akhir anda: "))
D=int(input("Masukkan 1 digit NIM terakhir anda: "))


#JENIS MEMBERSHIP PELANGGAN
if 1<=D<=4:
    member="Silver"
    mendapat_diskon=5/100
elif 5<=D<=7:
    member="Gold"
    mendapat_diskon=10/100
elif 8<=D<=9:
    member="Platinum"
    mendapat_diskon=15/100
else:
    print("Non-Member")

#METODE PEMBAYARAN
metode_pembayaran=(input("5. Metode Pembayaran yang digunakan adalah: "))
if metode_pembayaran=="Tunai":
    ketentuan=0 
elif metode_pembayaran=="QRIS":
    ketentuan=2500
elif metode_pembayaran=="Debit":
    ketentuan=5000    

#TOTAL BELANJA PELANGGAN
total_belanja=ABC*1000

#MENDAPATKAN DISKON
diskon=total_belanja*mendapat_diskon

#TOTAL SETELAH DISKON
total_setelah_diskon=total_belanja-diskon

#TOTAL BIAYA AKHIR
total_biaya_akhir=total_setelah_diskon + ketentuan

print(f"1. total belanja adalah Rp{total_belanja}")
print(f"2. jenis membership yang digunakan pelanggan adalah member {member}")
print(f"3. mendapatkan diskon sebesar Rp{diskon}")
print(f"4. total belanja setelah diskon adalah Rp{total_setelah_diskon}")
print(f"6. total biaya akhir yang harus dibayarkan pelanggan adalah Rp{total_biaya_akhir}")







