
import json
import os
from datetime import datetime

# ==========================================
# SISTEM PENJUALAN DAN STOK UMKM RISOL
# ==========================================

FILE_DATA = "data_risol.json"

# Data awal berdasarkan 12 varian dan harga dari wawancara.
# Stok merupakan ESTIMASI sementara per hari.
DATA_AWAL = [
    {"nama": "Risol Sayur", "harga": 4000, "stok": 25},
    {"nama": "Coklat Lumer", "harga": 5000, "stok": 18},
    {"nama": "Matcha Lumer", "harga": 5000, "stok": 12},
    {"nama": "Tuna Jagung", "harga": 5000, "stok": 15},
    {"nama": "Pizza", "harga": 5000, "stok": 15},
    {"nama": "Mayo Sosis", "harga": 6000, "stok": 18},
    {"nama": "Coklat Keju", "harga": 6000, "stok": 15},
    {"nama": "Oreo", "harga": 7000, "stok": 14},
    {"nama": "Oreo Tiramisu", "harga": 7000, "stok": 12},
    {"nama": "Abon Sapi", "harga": 7000, "stok": 12},
    {"nama": "Taro", "harga": 7000, "stok": 15},
    {"nama": "Red Velvet", "harga": 7000, "stok": 15}
]

produk = []
transaksi = []


# ==========================================
# PENYIMPANAN DAN PEMUATAN DATA
# ==========================================

def simpan_data():
    data = {
        "produk": produk,
        "transaksi": transaksi
    }

    try:
        with open(FILE_DATA, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    except OSError:
        print("Gagal menyimpan data.")


def muat_data():
    global produk, transaksi

    if os.path.exists(FILE_DATA):
        try:
            with open(FILE_DATA, "r", encoding="utf-8") as file:
                data = json.load(file)

            produk = data.get("produk", [])
            transaksi = data.get("transaksi", [])

        except (json.JSONDecodeError, OSError):
            print("File data tidak dapat dibaca.")
            produk = [item.copy() for item in DATA_AWAL]
            transaksi = []
    else:
        produk = [item.copy() for item in DATA_AWAL]
        transaksi = []
        simpan_data()


# ==========================================
# FUNGSI BANTUAN
# ==========================================

def format_rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def input_angka(pesan, minimal=0):
    while True:
        try:
            angka = int(input(pesan))

            if angka < minimal:
                print(f"Masukkan angka minimal {minimal}.")
            else:
                return angka

        except ValueError:
            print("Input harus berupa angka.")


def cari_index_produk(nama):
    for i, item in enumerate(produk):
        if item["nama"].lower() == nama.lower():
            return i
    return -1


def garis():
    print("=" * 65)


# ==========================================
# 1. MENAMPILKAN PRODUK
# ==========================================

def tampilkan_produk():
    garis()
    print("                 DAFTAR PRODUK RISOL")
    garis()

    if not produk:
        print("Belum ada produk.")
        return

    print(f"{'No':<5}{'Nama Produk':<25}{'Harga':<18}{'Stok':<10}")
    garis()

    for nomor, item in enumerate(produk, start=1):
        print(
            f"{nomor:<5}"
            f"{item['nama']:<25}"
            f"{format_rupiah(item['harga']):<18}"
            f"{item['stok']:<10}"
        )

    garis()

    total_stok = sum(item["stok"] for item in produk)
    print("Total stok seluruh produk:", total_stok, "buah")


# ==========================================
# 2. MENAMBAHKAN PRODUK
# ==========================================

def tambah_produk():
    garis()
    print("                 TAMBAH PRODUK")
    garis()

    nama = input("Nama produk: ").strip()

    if not nama:
        print("Nama produk tidak boleh kosong.")
        return

    if cari_index_produk(nama) != -1:
        print("Produk sudah terdaftar.")
        return

    harga = input_angka("Harga produk (Rp): ", 1)
    stok = input_angka("Jumlah stok: ", 0)

    produk.append({
        "nama": nama,
        "harga": harga,
        "stok": stok
    })

    simpan_data()
    print("Produk berhasil ditambahkan.")


# ==========================================
# 3. MENCARI PRODUK
# ==========================================

def cari_produk():
    garis()
    print("                  CARI PRODUK")
    garis()

    nama = input("Masukkan nama produk: ").strip()
    index = cari_index_produk(nama)

    if index == -1:
        print("Produk tidak ditemukan.")
    else:
        item = produk[index]
        print("Nama produk :", item["nama"])
        print("Harga       :", format_rupiah(item["harga"]))
        print("Stok        :", item["stok"], "buah")


# ==========================================
# 4. MENGUBAH PRODUK
# ==========================================

def ubah_produk():
    tampilkan_produk()

    nama = input("\nMasukkan nama produk yang ingin diubah: ").strip()
    index = cari_index_produk(nama)

    if index == -1:
        print("Produk tidak ditemukan.")
        return

    item = produk[index]

    print("\nTekan Enter jika tidak ingin mengubah data.")

    nama_baru = input("Nama baru [" + item["nama"] + "]: ").strip()
    harga_baru = input("Harga baru [" + str(item["harga"]) + "]: ").strip()
    stok_baru = input("Stok baru [" + str(item["stok"]) + "]: ").strip()

    if nama_baru:
        index_nama = cari_index_produk(nama_baru)

        if index_nama != -1 and index_nama != index:
            print("Nama produk tersebut sudah digunakan.")
            return

        item["nama"] = nama_baru

    try:
        if harga_baru:
            harga = int(harga_baru)
            if harga <= 0:
                print("Harga harus lebih dari 0.")
                return
            item["harga"] = harga

        if stok_baru:
            stok = int(stok_baru)
            if stok < 0:
                print("Stok tidak boleh negatif.")
                return
            item["stok"] = stok

    except ValueError:
        print("Harga dan stok harus berupa angka.")
        return

    simpan_data()
    print("Data produk berhasil diperbarui.")


# ==========================================
# 5. MENGHAPUS PRODUK
# ==========================================

def hapus_produk():
    tampilkan_produk()

    nama = input("\nMasukkan nama produk yang ingin dihapus: ").strip()
    index = cari_index_produk(nama)

    if index == -1:
        print("Produk tidak ditemukan.")
        return

    konfirmasi = input(
        "Yakin ingin menghapus " + produk[index]["nama"] + "? (y/n): "
    ).lower()

    if konfirmasi == "y":
        produk.pop(index)
        simpan_data()
        print("Produk berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


# ==========================================
# 6. MENAMBAH STOK
# ==========================================

def tambah_stok():
    tampilkan_produk()

    nama = input("\nNama produk yang akan ditambah stoknya: ").strip()
    index = cari_index_produk(nama)

    if index == -1:
        print("Produk tidak ditemukan.")
        return

    jumlah = input_angka("Jumlah stok yang ditambahkan: ", 1)
    produk[index]["stok"] += jumlah

    simpan_data()
    print("Stok berhasil ditambahkan.")
    print("Stok sekarang:", produk[index]["stok"], "buah")


# ==========================================
# 7. TRANSAKSI PENJUALAN
# ==========================================

def transaksi_penjualan():
    keranjang = []
    total_bayar = 0

    garis()
    print("                TRANSAKSI PENJUALAN")
    garis()

    if not produk:
        print("Belum ada produk yang tersedia.")
        return

    while True:
        tampilkan_produk()

        nama = input(
            "\nMasukkan nama produk (atau ketik 'selesai'): "
        ).strip()

        if nama.lower() == "selesai":
            break

        index = cari_index_produk(nama)

        if index == -1:
            print("Produk tidak ditemukan.")
            continue

        item = produk[index]
        jumlah = input_angka("Jumlah yang dibeli: ", 1)

        jumlah_di_keranjang = sum(
            barang["jumlah"]
            for barang in keranjang
            if barang["index"] == index
        )

        stok_tersedia = item["stok"] - jumlah_di_keranjang

        if jumlah > stok_tersedia:
            print("Stok tidak mencukupi.")
            print("Stok yang masih tersedia:", stok_tersedia)
            continue

        subtotal = item["harga"] * jumlah
        total_bayar += subtotal

        keranjang.append({
            "index": index,
            "nama": item["nama"],
            "harga": item["harga"],
            "jumlah": jumlah,
            "subtotal": subtotal
        })

        print("Produk berhasil dimasukkan ke keranjang.")
        print("Subtotal:", format_rupiah(subtotal))

    if not keranjang:
        print("Tidak ada produk dalam transaksi.")
        return

    garis()
    print("                  RINCIAN BELANJA")
    garis()

    for barang in keranjang:
        print(
            barang["nama"],
            "|",
            barang["jumlah"], "buah |",
            format_rupiah(barang["subtotal"])
        )

    garis()
    print("TOTAL PEMBAYARAN:", format_rupiah(total_bayar))

    uang_bayar = input_angka("Uang yang dibayarkan (Rp): ", total_bayar)
    kembalian = uang_bayar - total_bayar

    # Stok dikurangi setelah pembayaran berhasil.
    for barang in keranjang:
        produk[barang["index"]]["stok"] -= barang["jumlah"]

    data_transaksi = {
        "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "barang": [
            {
                "nama": barang["nama"],
                "harga": barang["harga"],
                "jumlah": barang["jumlah"],
                "subtotal": barang["subtotal"]
            }
            for barang in keranjang
        ],
        "total": total_bayar,
        "bayar": uang_bayar,
        "kembalian": kembalian
    }

    transaksi.append(data_transaksi)
    simpan_data()

    garis()
    print("             TRANSAKSI BERHASIL")
    garis()
    print("Total pembayaran :", format_rupiah(total_bayar))
    print("Uang diterima     :", format_rupiah(uang_bayar))
    print("Kembalian         :", format_rupiah(kembalian))
    print("Stok telah diperbarui.")
    garis()


# ==========================================
# 8. RIWAYAT TRANSAKSI
# ==========================================

def riwayat_transaksi():
    garis()
    print("                 RIWAYAT TRANSAKSI")
    garis()

    if not transaksi:
        print("Belum ada transaksi penjualan.")
        return

    for nomor, data in enumerate(transaksi, start=1):
        print(f"\nTransaksi ke-{nomor}")
        print("Tanggal:", data["tanggal"])

        for barang in data["barang"]:
            print(
                "-", barang["nama"],
                "|", barang["jumlah"], "buah",
                "|", format_rupiah(barang["subtotal"])
            )

        print("Total:", format_rupiah(data["total"]))
        print("Bayar:", format_rupiah(data["bayar"]))
        print("Kembalian:", format_rupiah(data["kembalian"]))
        garis()


# ==========================================
# 9. LAPORAN PENJUALAN DAN PENDAPATAN
# ==========================================

def laporan_penjualan():
    garis()
    print("              LAPORAN PENJUALAN")
    garis()

    if not transaksi:
        print("Belum ada data penjualan.")
        return

    total_pendapatan = 0
    total_produk_terjual = 0
    jumlah_transaksi = len(transaksi)

    rekap_produk = {}

    for data in transaksi:
        total_pendapatan += data["total"]

        for barang in data["barang"]:
            total_produk_terjual += barang["jumlah"]

            nama = barang["nama"]

            if nama not in rekap_produk:
                rekap_produk[nama] = {
                    "jumlah": 0,
                    "pendapatan": 0
                }

            rekap_produk[nama]["jumlah"] += barang["jumlah"]
            rekap_produk[nama]["pendapatan"] += barang["subtotal"]

    print("Jumlah transaksi       :", jumlah_transaksi)
    print("Total produk terjual   :", total_produk_terjual, "buah")
    print("Total pendapatan       :", format_rupiah(total_pendapatan))

    garis()
    print("              RINCIAN PER PRODUK")
    garis()

    for nama, data in rekap_produk.items():
        print("\nNama produk :", nama)
        print("Terjual     :", data["jumlah"], "buah")
        print("Pendapatan  :", format_rupiah(data["pendapatan"]))

    garis()


# ==========================================
# 10. MENU UTAMA
# ==========================================

def menu_utama():
    while True:
        print("\n")
        garis()
        print("       SISTEM PENJUALAN DAN STOK UMKM RISOL")
        garis()

        print("1.  Tampilkan daftar produk")
        print("2.  Tambah produk")
        print("3.  Cari produk")
        print("4.  Ubah data produk")
        print("5.  Hapus produk")
        print("6.  Transaksi penjualan")
        print("7.  Tambah stok produk")
        print("8.  Riwayat transaksi")
        print("9.  Laporan penjualan dan pendapatan")
        print("0.  Keluar")

        garis()

        pilihan = input("Pilih menu (0-9): ").strip()

        if pilihan == "1":
            tampilkan_produk()

        elif pilihan == "2":
            tambah_produk()

        elif pilihan == "3":
            cari_produk()

        elif pilihan == "4":
            ubah_produk()

        elif pilihan == "5":
            hapus_produk()

        elif pilihan == "6":
            transaksi_penjualan()

        elif pilihan == "7":
            tambah_stok()

        elif pilihan == "8":
            riwayat_transaksi()

        elif pilihan == "9":
            laporan_penjualan()

        elif pilihan == "0":
            simpan_data()
            print("Terima kasih telah menggunakan program.")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih menu 0-9.")


# ==========================================
# MENJALANKAN PROGRAM
# ==========================================

if __name__ == "__main__":
    muat_data()
    menu_utama()
