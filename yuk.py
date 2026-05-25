 
hp_prices = [
    ['iphone', 15000000],
    ['Samsung', 12000000],
    ['vivo', 9000000],
    ['oppo', 7000000]
]

def display_Menu():
    print("\nMenu:")
    print("1. Lihat seluruh data")
    print("2. Tambah data")
    print("3. Hapus data")
    print("4. Ubah harga")
    print("5. Hitung rata-rata harga")
    print("6. Keluar")


def lihat_data():
    print("\nData harga hp:")

    if not hp_prices:
        print("Tidak ada data.")
        return

    for i, (hp, harga) in enumerate(hp_prices, 1):
        print(f"{i}. {hp}: Rp {harga:,}")


def tambah_data():
    nama = input("Masukkan nama HP: ")
    while True:
        try:
            harga = int(input(f"Masukkan harga {nama}: Rp "))
            break
        except ValueError:
            print("Harga harus berupa angka. Coba lagi.")
    hp_prices.append([nama, harga])
    print(f"{nama} berhasil ditambahkan.")


def hapus_data():
    if not hp_prices:
        print("Tidak ada data untuk dihapus.")
        return

    lihat_data()
    while True:
        try:
            nomor = int(input("Masukkan nomor HP yang ingin dihapus: "))
            if 1 <= nomor <= len(hp_prices):
                dihapus = hp_prices.pop(nomor - 1)
                print(f"{dihapus[0]} berhasil dihapus.")
                break
            else:
                print(f"Nomor harus antara 1 dan {len(hp_prices)}.")
        except ValueError:
            print("Masukkan nomor yang valid.")


def ubah_harga():
    if not hp_prices:
        print("Tidak ada data.")
        return

    lihat_data()
    nama = input("Masukkan nama HP yang ingin diubah harganya: ")

    for hp in hp_prices:
        if hp[0].lower() == nama.lower():
            while True:
                try:
                    harga_baru = int(input(f"Masukkan harga baru untuk {hp[0]}: Rp "))
                    break
                except ValueError:
                    print("Harga harus berupa angka. Coba lagi.")
            hp[1] = harga_baru
            print(f"Harga {hp[0]} berhasil diubah menjadi Rp {harga_baru:,}.")
            return

    print(f"HP dengan nama '{nama}' tidak ditemukan.")


def rata_rata_harga():
    if not hp_prices:
        print("Tidak ada data untuk dihitung.")
        return

    total = sum(harga for _, harga in hp_prices)
    rata = total / len(hp_prices)
    print(f"\nJumlah data  : {len(hp_prices)} HP")
    print(f"Total harga  : Rp {total:,}")
    print(f"Rata-rata    : Rp {rata:,.0f}")


def main():
    while True:
        display_Menu()

        choice = input("Pilih menu (1-6): ")

        if choice == '1':
            lihat_data()

        elif choice == '2':
            tambah_data()

        elif choice == '3':
            hapus_data()

        elif choice == '4':
            ubah_harga()

        elif choice == '5':
            rata_rata_harga()

        elif choice == '6':
            print("Terima kasih!")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


main()
