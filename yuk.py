# =========================
# KASIR + LOGIN SYSTEM
# =========================

users = {}

# =========================
# REGISTER
# =========================
def register():
    print("\n=== REGISTER ===")
    username = input("Masukkan username: ")
    
    if username in users:
        print("Username sudah ada!\n")
        return False
    
    password = input("Masukkan password: ")
    users[username] = password
    print("Register berhasil!\n")
    return True

# =========================
# LOGIN
# =========================
def login():
    print("\n=== LOGIN ===")
    
    for i in range(3):  # maksimal 3x percobaan
        username = input("Username: ")
        password = input("Password: ")
        
        if username in users and users[username] == password:
            print("Login berhasil!\n")
            return True
        else:
            print("Login gagal!\n")
    
    print("Gagal login 3x!\n")
    return False

# =========================
# DATA KASIR
# =========================
menu_makanan = {
    1: {"nama": "Nasi Goreng", "harga": 15000},
    2: {"nama": "Mie Ayam", "harga": 12000},
    3: {"nama": "Es Teh", "harga": 5000},
    4: {"nama": "Jus Jeruk", "harga": 8000}
}

keranjang = []

# =========================
# FUNCTION KASIR
# =========================
def tampilkan_menu():
    print("\n=== MENU ===")
    for kode, item in menu_makanan.items():
        print(f"{kode}. {item['nama']} - Rp{item['harga']}")

def tambah_pesanan():
    tampilkan_menu()
    try:
        pilihan = int(input("Pilih menu: "))
        
        if pilihan in menu_makanan:
            jumlah = int(input("Jumlah: "))
            
            if jumlah > 0:
                item = menu_makanan[pilihan]
                keranjang.append({
                    "nama": item["nama"],
                    "harga": item["harga"],
                    "jumlah": jumlah
                })
                print("Pesanan ditambahkan!\n")
            else:
                print("Jumlah tidak valid!\n")
        else:
            print("Menu tidak ada!\n")
    except:
        print("Input salah!\n")

def hitung_total():
    total = 0
    for item in keranjang:
        total += item["harga"] * item["jumlah"]
    return total

def hitung_diskon(total):
    if total >= 50000:
        return total * 0.1
    return 0

def cetak_struk():
    print("\n=== STRUK ===")
    total = 0
    
    for item in keranjang:
        subtotal = item["harga"] * item["jumlah"]
        total += subtotal
        print(f"{item['nama']} x{item['jumlah']} = Rp{subtotal}")
    
    diskon = hitung_diskon(total)
    bayar = total - diskon
    
    print("------------------")
    print(f"Total  : Rp{total}")
    print(f"Diskon : Rp{int(diskon)}")
    print(f"Bayar  : Rp{int(bayar)}\n")

# =========================
# MENU KASIR
# =========================
def menu_kasir():
    while True:
        print("=== KASIR ===")
        print("1. Lihat Menu")
        print("2. Tambah Pesanan")
        print("3. Total")
        print("4. Cetak Struk")
        print("5. Logout")
        
        pilih = input("Pilih: ")
        
        if pilih == "1":
            tampilkan_menu()
        elif pilih == "2":
            tambah_pesanan()
        elif pilih == "3":
            print(f"Total: Rp{hitung_total()}\n")
        elif pilih == "4":
            cetak_struk()
        elif pilih == "5":
            print("Logout berhasil!\n")
            break
        else:
            print("Pilihan salah!\n")

# =========================
# MENU UTAMA (LOGIN SYSTEM)
# =========================
def menu_utama():
    while True:
        print("=== MENU UTAMA ===")
        print("1. Register")
        print("2. Login")
        print("3. Keluar")
        
        pilih = input("Pilih: ")
        
        if pilih == "1":
            if register():
                menu_kasir()
        elif pilih == "2":
            if login():
                menu_kasir()
        elif pilih == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!\n")

# JALANKAN PROGRAM
menu_utama()