# =============================================================
# Program Inventaris Toko Elektronik "Maju Jaya"
# =============================================================

# ==================== STRUKTUR DATA ====================
# 1. TUPLE: Data konstan (Immutable)
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# 2. LIST: Menyimpan banyak Dictionary (List of Dictionary)
database_barang = []

# 3. SET: Menyimpan ID barang unik untuk mencegah duplikasi data
set_id_terdaftar = set()

# ==================== FUNGSI BANTU ====================
def input_angka(prompt):
    """Meminta input bilangan bulat >= 0 sampai user memasukkan angka yang benar."""
    # [ERROR HANDLING] Menangkap error jika user tidak input angka
    while True:
        try:
            nilai = int(input(prompt))
            if nilai < 0:
                print("[ERROR] Angka tidak boleh negatif.")
                continue
            return nilai
        except ValueError:
            print("[ERROR] Input tidak valid. Masukkan angka (contoh: 5000000).")
 
def pilih_kategori():
    """Menampilkan isi tuple kategori lalu meminta user memilih salah satu."""
    print("Pilih Kategori:")
    # [LOOPING] Mengiterasi Tuple
    for i, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"  {i}. {kategori}")

    while True:
        try:
            pilihan = int(input("Masukkan nomor kategori: "))
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                return KATEGORI_BARANG[pilihan - 1]  # [TUPLE] Mengambil data dari tuple
            print(f"[ERROR] Pilih angka 1 sampai {len(KATEGORI_BARANG)}.")
        except ValueError:
            print("[ERROR] Input tidak valid. Masukkan angka.")

# ==================== FITUR 1: TAMBAH BARANG ====================
def tambah_barang():
    print("\n--- TAMBAH BARANG ---")
    id_barang = input("Masukkan ID Barang: ").strip().upper()

    if not id_barang:
        print("[ERROR] ID Barang tidak boleh kosong.")
        return

    # [SET] Validasi ID unik
    if id_barang in set_id_terdaftar:
        print(f"[ERROR] ID {id_barang} sudah terdaftar. Barang ditolak.")
        return

    nama = input("Masukkan Nama   : ").strip()
    if not nama:
        print("[ERROR] Nama tidak boleh kosong.")
        return

    harga = input_angka("Masukkan Harga  : ")
    stok = input_angka("Masukkan Stok   : ")
    kategori = pilih_kategori()

    # [DICTIONARY] Membuat record baru
    barang_baru = {
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    }

    # Memasukkan ke LIST dan SET
    database_barang.append(barang_baru)
    set_id_terdaftar.add(id_barang)

    print(f"[SUKSES] Barang {nama} berhasil ditambahkan!")

# ==================== FITUR 2: LIHAT SEMUA BARANG ====================
def lihat_semua_barang():
    print("\n--- DAFTAR BARANG ---")

    if len(database_barang) == 0:
        print("Belum ada data barang.")
        return

    # [STRING FORMATTING] Header tabel
    print(f"{'No':<4} | {'ID':<8} | {'Nama':<20} | {'Kategori':<12} | {'Harga':<15} | {'Stok':<5} | {'Keterangan'}")
    print("-" * 95)

    # [LOOPING] Mengiterasi List yang berisi Dictionary
    for i, brg in enumerate(database_barang, start=1):
        keterangan = "Stok Menipis" if brg["stok"] < 3 else ""
        harga_format = f"Rp {brg['harga']:,}".replace(",", ".")
        print(f"{i:<4} | {brg['id_barang']:<8} | {brg['nama']:<20} | {brg['kategori']:<12} | "
              f"{harga_format:<15} | {brg['stok']:<5} | {keterangan}")

    print("-" * 95)

# ==================== FITUR 3: HAPUS BARANG ====================
def hapus_barang():
    print("\n--- HAPUS BARANG ---")
    target_id = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()

    # [LOOPING & DICTIONARY] Mencari data di dalam List
    for brg in database_barang:
        # Menggunakan .get() untuk keamanan (menghindari KeyError)
        if brg.get("id_barang") == target_id:
            database_barang.remove(brg)          # Hapus dari LIST
            set_id_terdaftar.discard(target_id)  # Hapus dari SET
            print(f"[SUKSES] Barang {brg['nama']} (ID: {target_id}) berhasil dihapus.")
            return

    print("Barang tidak ditemukan.")

# ==================== MENU UTAMA ====================
def tampilkan_menu():
    print("\n" + "=" * 40)
    print("    INVENTARIS TOKO ELEKTRONIK MAJU JAYA")
    print("=" * 40)
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")
    print("=" * 40)

def jalankan_program():
    # [LOOPING] Program berjalan terus sampai user memilih keluar
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == '1':
            tambah_barang()
        elif pilihan == '2':
            lihat_semua_barang()
        elif pilihan == '3':
            hapus_barang()
        elif pilihan == '4':
            print("\nTerima kasih telah menggunakan sistem Maju Jaya. Sampai jumpa!")
            break  # Menghentikan loop
        else:
            print("\n[ERROR] Pilihan tidak valid. Masukkan angka 1-4.")

if __name__ == "__main__":
    jalankan_program()