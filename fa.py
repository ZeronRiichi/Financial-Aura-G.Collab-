import json
from datetime import datetime
from zoneinfo import ZoneInfo

try:
  with open("dataFA.json", "r") as file:
    data = json.load(file)
except FileNotFoundError:
  data = {
  "saldo": 0, #saldo yang bakal terus berkurang
  "pemasukkan": 0, #untuk masukin tiap pemasukkan kedalam saldo dan totalPemasukan
  "totalPemasukkan": 0, #untuk menyimpan total dari keseluruhan pemasukan
  "namaPengeluaran": "-", #menyimpan input namaPengeluaran
  "nominalPengeluaran": 0, #menyimpan input nominalPengeluaran
  "dataPengeluaran": {}, #menyimpan data pengeluaran {nama: nominal}
  "totalPengeluaran": 0, #menyimpan total dari seluruh pengeluaran
  "targetTabungan": 0, #menyimpan target tabungan
  "riwayat": [] #mencatat riwayat 3 terakhir
  }
  
  with open("dataFA.json", "w") as file:
    json.dump(data, file, indent=4)
    

#!!FUNCTION DISINI:
def tambahPemasukan():
  data["pemasukkan"] = int(input("Masukkan pemasukan: "))
    
  if data["pemasukkan"] > 0:
    data["saldo"] += data["pemasukkan"]
    
    data["totalPemasukkan"] += data["pemasukkan"]

    formatAngka = f"{data["pemasukkan"]:,}"
    riwayat("Menambah pemasukkan", formatAngka)
    simpan()

    print("<Pemasukkan berhasil ditambahkan>")
  else:
    print("<Pemasukkan tidak valid!>")
    
def tambahPengeluaran():
  namaPengeluaran = input("Masukkan nama pengeluaran: ")
  namaPengeluaran = namaPengeluaran.strip()
  if namaPengeluaran:
    nominalPengeluaran = int(input("Nominal: "))

    if nominalPengeluaran <= 0:
      print("<Pengeluaran harus diatas 0!>")
    elif nominalPengeluaran > data["saldo"]:
      print("<Saldo tidak cukup!>")
    else:
      #kode untuk jika ga ada yang salah:
      data["saldo"] -= nominalPengeluaran
      
      data["namaPengeluaran"] = namaPengeluaran
      data["nominalPengeluaran"] = nominalPengeluaran
        
      if namaPengeluaran in data["dataPengeluaran"]:
        data["dataPengeluaran"][namaPengeluaran] += nominalPengeluaran
      else:
        data["dataPengeluaran"][namaPengeluaran] = nominalPengeluaran
      data["totalPengeluaran"] += nominalPengeluaran

      formatRiwayat = f"{data["nominalPengeluaran"]:,} ({data["namaPengeluaran"]})"
      riwayat("Menambah pengeluaran", formatRiwayat)
      simpan()

      print("<Pengeluaran berhasil ditambahkan>")
  else:
    print("<Nama pengeluaran tidak valid!>")
      
def tambahTargetTabungan():
  targetTabungan = int(input("Masukkan target tabungan: "))

  if targetTabungan > 0:
    data["targetTabungan"] = targetTabungan

    formatAngka = f"{data["targetTabungan"]:,}"
    riwayat("Mengubah target tabungan", formatAngka)
    simpan()

    print("<Target tabungan berhasil \ndiperbarui>")
  else:
    print("<Target tabungan tidak valid!>")
    
def lihatRiwayatTerakhir():
  if len(data["riwayat"]) == 0:
    print("<Belum ada riwayat apapun>")
  else:
    for i in range(len(data["riwayat"])):
      print(data["riwayat"][i])
  
def lihatData():
  if data["totalPemasukkan"]:
    #Tampilkan Data:
    #total pemasukkan:
    print(f"Total Pemasukkan: Rp.{data["totalPemasukkan"]:,}")
  else:
    print("<Belum ada pemasukkan!>")
    #saldo
  print(f"Saldo: Rp.{data["saldo"]:,}")
  print("---------------------------------")
    #pengeluaran
  if data["dataPengeluaran"]:
    print("Pengeluaran:")
    for nama, nominal in data["dataPengeluaran"].items():
      print(f"{nama}: Rp.{nominal:,}")
    print(f"Total: Rp.{data["totalPengeluaran"]:,}")
    print("---------------------------------")
  else:
    print("<Belum ada pengeluaran!>")
    #target tabungan
  try:
    #menghitung persentase progress tabungan
    persentaseTabungan = (data["saldo"] / data["targetTabungan"]) * 100

    if persentaseTabungan > 100:
      statusTabungan = "Melebihi target!"
    elif persentaseTabungan == 100:
      statusTabungan = "Sudah sesuai target!"
    elif persentaseTabungan > 80:
      statusTabungan = "Hampir menyentuh target!"
    elif persentaseTabungan > 50:
      statusTabungan = "Melebihi setengah target!"
    elif persentaseTabungan > 0:
      statusTabungan = "Masih sedikit!"
    elif persentaseTabungan == 0:
      statusTabungan = "Belum ada progress!"
    else:
      statusTabungan = "Saldo tidak valid!"
    print(f"Target Tabungan: Rp.{data["targetTabungan"]:,}")
    #progress
    print(f"Progress: {persentaseTabungan:.2f}%")
    #status
    print(f"Status: {statusTabungan}")
  except ZeroDivisionError:
    print("<Target tabungan belum\nditentukan!>")
  
def laporanKeuangan():
  if data["totalPemasukkan"] > 0:
    #financial health:
    try:
      persentasePengeluaran = (data["totalPengeluaran"] / data["totalPemasukkan"]) * 100
    except ZeroDivisionError:
      persentasePengeluaran = 0
    try:
      persentaseSaldo = (data["saldo"] / data["totalPemasukkan"]) * 100
    except ZeroDivisionError:
      persentaseSaldo = 0

    #LAYOUT pt 1:
    print("=================================")
    print("        LAPORAN KEUANGAN")
    print("=================================")
    print("[1] KESEHATAN FINANSIAL")
    print("---------------------------------")
    print(f"Total pemasukkan: Rp.{data["totalPemasukkan"]:,}")
    print(f"Total pengeluaran: Rp.{data["totalPengeluaran"]:,}")
    print(f"Saldo: Rp.{data["saldo"]:,}")
    
    print(f"\nPersentase Pengeluaran: {persentasePengeluaran:.2f}%")
    print(f"Persentase Saldo: {persentaseSaldo:.2f}%")
    print("---------------------------------")
  else:
    print("<Belum ada pemasukkan!>")

    
  if data["dataPengeluaran"]: #ngecek apakah dataPengeluaran ada datanya atau kosong 
    #spending pattern:
    persentaseTiapPengeluaran = {}
    rasioTerbesar = 0
    namaTerbesar = "-"

    for nama, nominal in data["dataPengeluaran"].items(): #perulangan untuk ngitung tiap rasio
      rasio = (nominal / data["totalPengeluaran"]) * 100
      persentaseTiapPengeluaran[nama] = rasio
    
    for nama, rasio in persentaseTiapPengeluaran.items(): #perulangam untuk ngecek rasio terbesar
      if rasio > rasioTerbesar:
        rasioTerbesar = rasio
        namaTerbesar = nama


    #LAYOUT pt2:
    print("[2] PERSENTASE PENGELUARAN")
    print("---------------------------------")
    #menampilkan seluruh rasio pengeluaran beserta namanya
    for nama, rasio in persentaseTiapPengeluaran.items():
      print(f"{nama}: {rasio:.2f}%")
    print("---------------------------------")
    print("[3] PENGELUARAN TERBESAR")
    print("---------------------------------")
    print(f"Pengeluaran terbesar: {namaTerbesar}")
    print(f"Persentase terbesar: {rasioTerbesar:.2f}%")
    print("---------------------------------")
    print("[4] KESIMPULAN")
    print("---------------------------------")
    analisisKeuangan(persentasePengeluaran)
    analisisPengeluaran(rasioTerbesar, namaTerbesar)
    print("=================================")
  else:
    print("<Belum ada data pengeluaran!>")

def hapusSeluruhData():
  global data

  konfirmasi = input("Yakin ingin menghapus data?\nData tidak dapat dipulihkan!\n(y/n):")
  if konfirmasi == "y" or konfirmasi == "Y":
    data = {
    "saldo": 0, #saldo yang bakal terus berkurang
    "pemasukkan": 0, #untuk masukin tiap pemasukkan kedalam saldo dan totalPemasukan
    "totalPemasukkan": 0, #untuk menyimpan total dari keseluruhan pemasukan
    "namaPengeluaran": "-", #menyimpan input namaPengeluaran
    "nominalPengeluaran": 0, #menyimpan input nominalPengeluaran
    "dataPengeluaran": {}, #menyimpan data pengeluaran {nama: nominal}
    "totalPengeluaran": 0, #menyimpan total dari seluruh pengeluaran
    "targetTabungan": 0, #menyimpan target tabungan
    "riwayat": [] #mencatat riwayat terakhir
    }

    with open("dataFA.json", "w") as file:
      json.dump(data, file, indent=4)

    print("<Data dihapus>")
    
  elif konfirmasi == "n" or konfirmasi == "N":
    print("<Dibatalkan>")
  else:
    print("Masukkan y/n!")

#Function tambahan:
def validasi(fungsi, menu):
  try:
    fungsi()
  except ValueError:
    print(f"<{menu} tidak valid!>")
    

def menu():
  print("=================================")
  print("         FINANCIAL AURA")
  print("=================================")
  print("1. Tambah pemasukkan")
  print("2. Tambah pengeluaran")
  print("3. Tambah target tabungan")
  print("4. Lihat riwayat terakhir")
  print("5. Lihat data")
  print("6. Laporan keuangan")
  print("7. Hapus seluruh data")
  print("0. Keluar")
  print("---------------------------------")

def analisisKeuangan(persentasePengeluaran):
  if data["saldo"] > 0:
    if persentasePengeluaran >= 80:
      print("Saldo tersisa sedikit,\n pengeluaran hampir \nmenghabiskan pemasukan.")
    elif persentasePengeluaran >= 50:
      print("Saldo masih tersedia,\n tetapi sebagian besar \npemasukan telah digunakan.")
    elif persentasePengeluaran >= 20:
      print("Saldo masih tersedia\ndan pengeluaran relatif terkendali.")
    else:
      print("Saldo masih tersedia\ndan pengeluaran relatif rendah.")
  else:
    if persentasePengeluaran > 0:
      print("Saldo habis, seluruh\n pemasukan telah digunakan.")
    else:
      print("Belum ada pemasukan\nmaupun pengeluaran.")
      
def simpan():
  with open("dataFA.json", "w") as file:
    json.dump(data, file, indent=4)

    
def analisisPengeluaran(rasioTerbesar, namaTerbesar):
  if rasioTerbesar >= 80:
    print(f"\nPengeluaran terbesar berasal \ndari kategori {namaTerbesar}, \nsebesar {rasioTerbesar:.2f}% dari total \npengeluaran.")
    print(f"!Harap kurangi pengeluaran \nuntuk {namaTerbesar}.")
  elif rasioTerbesar >= 50:
    print(f"\nPengeluaran terbesar berasal \ndari kategori {namaTerbesar}, \nsebesar {rasioTerbesar:.2f}% dari total \npengeluaran.")
    print(f"Sebaiknya kurangi pengeluaran \nuntuk {namaTerbesar}.")
  elif rasioTerbesar >= 30:
    print(f"\nPengeluaran terbesar berasal \ndari kategori {namaTerbesar}, \nsebesar {rasioTerbesar:.2f}% dari total \npengeluaran.")
    print(f"Boleh dikurangi pengeluaran \nuntuk {namaTerbesar}")
  else:
    print(f"\nPengeluaran terbesar berasal \ndari kategori {namaTerbesar}, \nsebesar {rasioTerbesar:.2f}% dari total \npengeluaran.")

def riwayat(keterangan, nilai):
  sekarang = datetime.now(ZoneInfo("Asia/Jakarta"))
  waktu = sekarang.strftime("%y/%m/%d, %H.%M.%S WIB")
  isiRiwayat = f"{waktu}:\n{keterangan}\nNominal: Rp.{nilai}"
  data["riwayat"].insert(0, isiRiwayat)
  #pengecekan apakah riwayat melebihi batas (3)
  if len(data["riwayat"]) > 3:
    data["riwayat"].pop()
  
#!!KODE INTI:
while True:
  menu()
  pilihan = input("Masukkan pilihanmu: ")
  print("=================================")

  if pilihan == "1":
    validasi(tambahPemasukan, "Pemasukkan")

  elif pilihan == "2":
    validasi(tambahPengeluaran, "Pengeluaran")

  elif pilihan == "3":
    validasi(tambahTargetTabungan, "Target Tabungan")
      
  elif pilihan == "4":
    lihatRiwayatTerakhir()
    
  elif pilihan == "5":
    lihatData()

  elif pilihan == "6":
    laporanKeuangan()

  elif pilihan == "7":
    hapusSeluruhData()
    
  elif pilihan == "0":
    break
  else:
    print("<Menu tidak ditemukan!>")