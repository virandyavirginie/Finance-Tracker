import json
from datetime import datetime #ini buat otomatis tanggal

# ini buat load save otomatis
def load_data():
    try:
        with open("transaksi.json", "r") as f: #buka file transaksi.json buat dibaca (r = read).
            return json.load(f)
    except FileNotFoundError:
        return []

def load_budget(): #ini sama kaya load data bedanya ini buat budget
    try:
        with open("budget.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data():
    with open("transaksi.json", "w") as f:
        json.dump(transaksi, f, indent=4) #indent=4 bikin tiap level berindentasi 4 spasi supaya mudah dibaca
    with open("budget.json", "w") as f:
        json.dump(budget, f, indent=4)

transaksi = load_data()
budget = load_budget()

kategori_expenses = ["Makanan", "Transport", "Hiburan", "Dana Darurat"]
kategori_income = ["Gaji", "Bonus", "Investasi"]

#ini buat ngitung saldo awal / total saldonya
def hitung_saldo():
    saldo = 0
    for t in transaksi:
        if t["tipe"] == "income":
            saldo += t["nominal"]
        else:
            saldo -= t["nominal"]
    return saldo

saldo_total = hitung_saldo()

#menu
def menu():
    print("\n" + "="*50)
    print("💰 FINANCE TRACKER - MANAJER KEUANGAN")
    print("="*50)
    print("1. 📥 Input Transaksi Baru")
    print("3. ⚡ Kelola Budget")
    print("3. 🔍 Tampilkan Transaksi")
    print("4. 🚪 Keluar\n")

#input transaksi
def input_transaksi():
    #ini karna variabel ada di dlm fungsi jadi pake global biar var jadi global kaya var diluar fungsi biasa
    global saldo_total 

    print("\n--- INPUT TRANSAKSI ---")
    print("1. Income - Pemasukan")
    print("2. Expenses - Pengeluaran")
    tipe_pilih = input("Pilih jenis [1/2]: ")

    if tipe_pilih == "1":
        tipe = "income"
        kategori_list = kategori_income
    elif tipe_pilih == "2":
        tipe = "expenses"
        kategori_list = kategori_expenses
    else:
        print("Pilihan salah.")
        return
    
    # pilihan angka
    for i, k in enumerate(kategori_list, 1):
        print(f"{i}. {k}")
    kategori = kategori_list[int(input("Pilih kategori: ")) - 1]

    nominal = int(input("Masukkan nominal: "))
    tanggal = datetime.now().strftime("%Y-%m-%d")

    transaksi.append({
        "tipe": tipe,
        "kategori": kategori,
        "nominal": nominal,
        "tanggal": tanggal
    })

    # hitung saldo
    saldo_total += nominal if tipe == "income" else -nominal

    save_data() #ini bagian auto savenya

    print(f"✔ Transaksi tersimpan! Saldo sekarang: {saldo_total}")

#budget
def kelola_budget():
    print("\n--- KELOLA BUDGET ---")
    print("1. Atur Budget")
    print("2. Lihat Budget")
    print("3. Kembali")

    pilih = input("Pilih: ")

    if pilih == "1":
        atur_budget()
    elif pilih == "2":
        lihat_budget()


def atur_budget():
    for i, k in enumerate(kategori_expenses, 1):
        print(f"{i}. {k}")
    kategori = kategori_expenses[int(input("Pilih kategori: ")) - 1]

    nominal = int(input("Masukkan budget: "))
    budget[kategori] = nominal

    save_data()

    print(f"✔ Budget {kategori} disimpan.")


def lihat_budget():
    print("\n--- SEMUA BUDGET ---")
    if not budget:
        print("Belum ada budget.")
        return

    for k, v in budget.items():
        print(f"{k}: {v}")
    print("---------------------")
    print(f"Total Budget: {sum(budget.values())}")

#tampil transaksi
def tampilkan_transaksi():
    if not transaksi:
        print("Belum ada transaksi.")
        return

    print("\n--- RIWAYAT TRANSAKSI ---")
    for t in transaksi:
        print(f"{t['tanggal']} | {t['tipe']} | {t['kategori']} | {t['nominal']}")

    print("\nSaldo Saat Ini:", saldo_total)

#main
def main():
    while True:
        menu()
        pilih = input("Pilih menu: ")

        if pilih == "1":
            input_transaksi()
        elif pilih == "2":
            kelola_budget()
        elif pilih == "3":
            tampilkan_transaksi()
        elif pilih == "4":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")

main()

