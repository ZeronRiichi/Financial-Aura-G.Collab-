# Financial-Aura (G.Collab)
Ini adalah versi alternatif kode program Financial Aura yang khusus dijalankan di Google Collab, isinya sama hanya module datetime yang berbeda. 

##Perbedaan Financial Aura VS Financial Aura (G. Collab):

**Financial Aura:**

- Tidak menggunakan module zoneinfo
- Fitur riwayat dapat mengambil waktu user dengan tepat dan akurat
- Tidak bisa dijalankan di Google Collab karena module datetime jika dijalankan di Google Collab akan mengambil waktu sesuai server Google Collab, bukan perangkat user

**Financial Aura (G. Collab):**

- Menggunakan module zoneinfo
- Fitur riwayat mengambil waktu berdasarkan zona yang di atur, jadi tidak fleksibel
- Bisa dijalankan di Google Collab


**Cara mengubah zona waktu:**


Di line 289, pada bagian function riwayat, dibagian ini:

```bash
  sekarang = datetime.now(ZoneInfo("Asia/Jakarta")) 
```

Ubah "Asia/Jakarta" menjadi waktu yang diinginkan, lalu kamu bisa mengubah line 290 pada bagian:

```bash
  waktu = sekarang.strftime("%y/%m/%d, %H.%M.%S WIB")
```

Pada bagian "WIB" untuk di ganti sesuai zona waktu yang digunakan tadi, atau bisa di hapus saja.
