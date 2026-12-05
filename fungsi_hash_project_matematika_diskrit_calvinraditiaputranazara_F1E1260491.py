tabel = ["Kosong", "Kosong", "Kosong", "Kosong", "Kosong", "Kosong", "Kosong"]
ukuran = 7

print("=== SISTEM PENYIMPANAN DATA MAHASISWA ===")

for i in range(1, 4):
    print(f"\nMasukkan Data ke-{i}:")
    nim = int(input("Masukkan NIM (angka) : "))
    nama = input("Masukkan Nama        : ")
    
    indeks = nim % ukuran
    print(f"Hasil hitung modulo ({nim} mod {ukuran}) = {indeks}")
    
    if tabel[indeks] == "Kosong":
        tabel[indeks] = f"{nim} - {nama}"
        print(f"-> Berhasil disimpan di indeks ke-{indeks}")
    else:
        indeks_baru = (indeks + 1) % ukuran
        tabel[indeks_baru] = f"{nim} - {nama}"
        print(f"-> Terjadi tabrakan di indeks {indeks}! Digeser ke indeks ke-{indeks_baru}")

print("\n=== ISI TABEL HASH SAAT INI ===")
for i in range(ukuran):
    print(f"Indeks {i} : {tabel[i]}")

print("\n=== PENCARIAN DATA MAHASISWA ===")
cari_nim = int(input("Masukkan NIM yang dicari: "))
indeks_cari = cari_nim % ukuran

if str(cari_nim) in tabel[indeks_cari]:
    print(f"Data ditemukan di indeks ke-{indeks_cari}: {tabel[indeks_cari]}")
elif str(cari_nim) in tabel[(indeks_cari + 1) % ukuran]:
    indeks_geser = (indeks_cari + 1) % ukuran
    print(f"Data ditemukan di indeks ke-{indeks_geser} (hasil geser): {tabel[indeks_geser]}")
else:
    print("Data NIM tersebut tidak ditemukan di tabel.")
