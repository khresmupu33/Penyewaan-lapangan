import time

print('===== Sistem Penyewaan Lapangan Olahraga =====')

daftar_sesi = [
    'Futsal Pagi', 'Futsal Sore',
    'Basket Pagi', 'Basket Sore',
    'Badminton Pagi', 'Badminton Sore',
    ' ', ' ', ' ', ' '
]

daftar_lapangan = ['Futsal', 'Basket', 'Badminton']
daftar_kapasitas = [6, 6, 6, 6, 6, 6, 0, 0, 0, 0]
daftar_harga = [80000, 85000, 90000, 95000, 100000, 105000, 0, 0, 0, 0]
Jumlah_penyewa = [0] * 10
data_penyewa = [[] for _ in range(10)]

total_people = 0
total_income = 0
Jumlah_kapasitas = 45
Tue = 2
data = 6

print("=== Daftar Sesi Sementara ===")
for i in range(0, data):
    print(
        i + 1, ".",
        daftar_sesi[i],
        ":",
        daftar_kapasitas[i],
        "penyewa | harga",
        daftar_harga[i]
    )
time.sleep(2)

while Tue != 1:
    print("++++++++++++++++++++++++++++++")
    print("=== Pilih Fungsi ===")
    print("1. Mengisi sesi Lapangan yang baru.")
    print("2. Membatasi kapasitas sesuai kuota yang baru.")
    print("3. Memberi harga ke setiap sesi yang baru.")
    print("4. Menyimpan nama penyewa.")
    print("5. Menghitung total penyewa dan pemasukan.")
    print("6. Lihat daftar penyewa per sesi")
    print("0. Hentikan program.")

    Pilihan_fungsi = int(input('Masukkan pilihan (0-6): '))

    # ---------- 1. Isi sesi ----------
    if Pilihan_fungsi == 1:
        print("--- Isi sesi lapangan ---")
        data = int(input("Masukkan jumlah sesi lapangan hari ini (maks 10): "))

        print("--- Pilihan Lapangan ---")
        for i in range(0, len(daftar_lapangan)):
            print(i + 1, ".", daftar_lapangan[i])

        print("--- Daftar Isi ---")
        for i in range(0, data):
            lapangan = input(f"Masukkan Sesi Lapangan {i+1} (Contoh: Futsal Pagi): ")
            daftar_sesi[i] = lapangan

    # ---------- 2. Isi kapasitas ----------
    elif Pilihan_fungsi == 2:
        print("--- Isi Kapasitas ---")
        for i in range(0, data):
            kapasitas = int(input(f"Masukkan kapasitas {daftar_sesi[i]}: "))
            daftar_kapasitas[i] = kapasitas
            print(daftar_sesi[i], ":", daftar_kapasitas[i])

    # ---------- 3. Isi harga ----------
    elif Pilihan_fungsi == 3:
        print("--- Isi Harga ---")
        for i in range(0, data):
            harga = int(input(f"Masukkan harga {daftar_sesi[i]}: "))
            daftar_harga[i] = harga

    # ---------- 4. Input penyewa ----------
    elif Pilihan_fungsi == 4:
        print("--- Pilih Lapangan ---")
        kuota_penuh = 0
        for i in range(0, data):
            print(i + 1, ".", daftar_sesi[i])

        print("0. Selesai")

        while True:
            pilihan = int(input(f"Pilih sesi (0-{data}): "))

            if pilihan == 0:
                print("Selesai")
                break

            lap = pilihan - 1

            if lap < 0 or lap >= data:
                print("Pilihan tidak valid")
                continue

            if Jumlah_penyewa[lap] >= daftar_kapasitas[lap]:
                print("Kuota penuh!")
                kuota_penuh = kuota_penuh + 1
                if kuota_penuh == data:
                    break
                continue

            nama = input("Masukkan nama penyewa: ")

            Jumlah_penyewa[lap] += 1
            total_people += 1
            total_income += daftar_harga[lap]
            data_penyewa[lap].append(nama)

            print("Berhasil disimpan untuk", daftar_sesi[lap])

    # ---------- 5. Laporan total ----------
    elif Pilihan_fungsi == 5:
        print("--- Pemasukkan ---")
        for i in range(0, data):
            print(daftar_sesi[i], ":", Jumlah_penyewa[i])

        print("Total penyewa :", total_people)
        print("Total pemasukan :", total_income)
        time.sleep(2)

    # ---------- 6. Tampilkan daftar penyewa ----------
    elif Pilihan_fungsi == 6:
        print("=== DAFTAR PENYEWA ===")
        for i in range(0, data):
            print("\n", daftar_sesi[i])

            if len(data_penyewa[i]) == 0:
                print("- Belum ada penyewa")
            else:
                for nama in data_penyewa[i]:
                    print("-", nama)

    # ---------- 0. Keluar ----------
    elif Pilihan_fungsi == 0:
        print("PROGRAM TELAH SELESAI")
        Tue = 1

    else:
        print("Pilihan tidak valid")

