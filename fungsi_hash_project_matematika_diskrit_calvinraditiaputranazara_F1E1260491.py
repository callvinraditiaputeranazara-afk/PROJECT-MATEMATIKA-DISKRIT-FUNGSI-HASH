UKURAN_TABEL = 7
tabel_hash = [None] * UKURAN_TABEL

def fungsi_hash(nim):
    return nim % UKURAN_TABEL

def tambah_data(nim, nama):
    indeks_awal = fungsi_hash(nim)
    indeks = indeks_awal
    langkah = 0
    
    while tabel_hash[indeks] is not None:
        langkah += 1
        if langkah >= UKURAN_TABEL:
            print(f"Gagal menyimpan ({nim}, {nama}): Tabel sudah penuh!")
            return
        indeks = (indeks_awal + langkah) % UKURAN_TABEL
        
    tabel_hash[indeks] = (nim, nama)
    print(f"Data ({nim}, {nama}) disimpan di indeks ke-{indeks}")

def cari_data(nim):
    indeks_awal = fungsi_hash(nim)
    indeks = indeks_awal
    langkah = 0
    
    while tabel_hash[indeks] is not None and langkah < UKURAN_TABEL:
        nim_tersimpan, nama_tersimpan = tabel_hash[indeks]
        if nim_tersimpan == nim:
            return f"Ditemukan di indeks ke-{indeks}: ({nim_tersimpan}, {nama_tersimpan})"
        langkah += 1
        indeks = (indeks_awal + langkah) % UKURAN_TABEL
        
    return "Data tidak ditemukan"

tambah_data(13521001, "Budi")   
tambah_data(13521008, "Siti")   
tambah_data(13521003, "Andi")   

print("\nIsi Tabel Hash:", tabel_hash)
print("Hasil Pencarian:", cari_data(13521008))