import json
import os
from datetime import datetime

DATA_FILE = "data.json"

saldo = 0
transactions = []


def load_data():
    global saldo, transactions
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                saldo = data.get('saldo', 0)
                transactions = data.get('transactions', [])
        except Exception:
            saldo = 0
            transactions = []
    else:
        saldo = 0
        transactions = []


def save_data():
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump({'saldo': saldo, 'transactions': transactions}, f)
    except Exception as e:
        print("Gagal menyimpan data:", e)


def tambah_pemasukan():
    global saldo, transactions
    try:
        jumlah_input = input("Masukkan jumlah pemasukan: ")
        jumlah = float(jumlah_input)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0")
            return
        saldo += jumlah
        transactions.append({
            'type': 'pemasukan',
            'amount': jumlah,
            'time': datetime.now().isoformat()
        })
        save_data()
        jumlah_display = int(jumlah) if jumlah.is_integer() else jumlah
        print(f"Pemasukan sebesar {jumlah_display} berhasil ditambahkan.")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")


def tambah_pengeluaran():
    global saldo, transactions
    try:
        jumlah_input = input("Masukkan jumlah pengeluaran: ")
        jumlah = float(jumlah_input)
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0")
            return
        if saldo < jumlah:
            print("Saldo tidak cukup.")
            return
        saldo -= jumlah
        transactions.append({
            'type': 'pengeluaran',
            'amount': jumlah,
            'time': datetime.now().isoformat()
        })
        save_data()
        jumlah_display = int(jumlah) if jumlah.is_integer() else jumlah
        print(f"Pengeluaran sebesar {jumlah_display} berhasil dikurangkan dari saldo.")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")


def lihat_saldo():
    global saldo
    if isinstance(saldo, float):
        saldo_display = int(saldo) if saldo.is_integer() else round(saldo, 2)
    else:
        saldo_display = saldo
    print("--- Saldo Saat Ini ---")
    print(f"Rp {saldo_display}")
    print("----------------------")


def laporan():
    global transactions
    print("--- Laporan Rekap ---")
    if not transactions:
        print("Belum ada transaksi.")
        print("---------------------")
        return
    total_pemasukan = sum(t['amount'] for t in transactions if t.get('type') == 'pemasukan')
    total_pengeluaran = sum(t['amount'] for t in transactions if t.get('type') == 'pengeluaran')
    count_in = sum(1 for t in transactions if t.get('type') == 'pemasukan')
    count_out = sum(1 for t in transactions if t.get('type') == 'pengeluaran')
    print(f"Total pemasukan  : Rp {round(total_pemasukan,2)} ({count_in} transaksi)")
    print(f"Total pengeluaran: Rp {round(total_pengeluaran,2)} ({count_out} transaksi)")
    print("")
    print("Transaksi terakhir:")
    for t in transactions[-10:][::-1]:
        t_type = 'IN' if t.get('type') == 'pemasukan' else 'OUT'
        amt = int(t['amount']) if isinstance(t['amount'], float) and t['amount'].is_integer() else round(t['amount'],2)
        print(f"{t.get('time', '')} | {t_type} | Rp {amt}")
    print("---------------------")


def menu():
    print("=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Keluar")
    print("5. Laporan (rekap pemasukan & pengeluaran)")


if __name__ == '__main__':
    load_data()
    while True:
        menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_pemasukan()
        elif pilihan == "2":
            tambah_pengeluaran()
        elif pilihan == "3":
            lihat_saldo()
        elif pilihan == "4":
            print("Terima kasih!")
            break
        elif pilihan == "5":
            laporan()
        else:
            print("Pilihan tidak valid")