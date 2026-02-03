import json
import os
from datetime import datetime

class PengelolaUangSaku:
    def __init__(self, file_data='data_uang_saku.json'):
        self.file_data = file_data
        self.saldo = 0
        self.riwayat = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.file_data):
            with open(self.file_data, 'r') as f:
                data = json.load(f)
                self.saldo = data.get('saldo', 0)
                self.riwayat = data.get('riwayat', [])

    def save_data(self):
        data = {
            'saldo': self.saldo,
            'riwayat': self.riwayat
        }
        with open(self.file_data, 'w') as f:
            json.dump(data, f, indent=4)

    def tambah_pemasukan(self, jumlah, deskripsi):
        self.saldo += jumlah
        transaksi = {
            'tanggal': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'tipe': 'pemasukan',
            'jumlah': jumlah,
            'deskripsi': deskripsi
        }
        self.riwayat.append(transaksi)
        self.save_data()
        print(f"Pemasukan sebesar Rp{jumlah} berhasil ditambahkan. Saldo sekarang: Rp{self.saldo}")

    def tambah_pengeluaran(self, jumlah, deskripsi):
        if jumlah > self.saldo:
            print("Pengeluaran melebihi saldo yang tersedia!")
            return
        self.saldo -= jumlah
        transaksi = {
            'tanggal': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'tipe': 'pengeluaran',
            'jumlah': jumlah,
            'deskripsi': deskripsi
        }
        self.riwayat.append(transaksi)
        self.save_data()
        print(f"Pengeluaran sebesar Rp{jumlah} berhasil ditambahkan. Saldo sekarang: Rp{self.saldo}")

    def lihat_saldo(self):
        print(f"Saldo saat ini: Rp{self.saldo}")

    def lihat_riwayat(self):
        if not self.riwayat:
            print("Belum ada riwayat transaksi.")
            return
        print("Riwayat Transaksi:")
        for transaksi in self.riwayat:
            print(f"{transaksi['tanggal']} - {transaksi['tipe'].capitalize()}: Rp{transaksi['jumlah']} - {transaksi['deskripsi']}")

def main():
    pengelola = PengelolaUangSaku()
    while True:
        print("\n=== Pengelola Uang Saku ===")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Saldo")
        print("4. Lihat Riwayat")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1':
            try:
                jumlah = int(input("Masukkan jumlah pemasukan: "))
                deskripsi = input("Masukkan deskripsi: ")
                pengelola.tambah_pemasukan(jumlah, deskripsi)
            except ValueError:
                print("Jumlah harus berupa angka!")
        elif pilihan == '2':
            try:
                jumlah = int(input("Masukkan jumlah pengeluaran: "))
                deskripsi = input("Masukkan deskripsi: ")
                pengelola.tambah_pengeluaran(jumlah, deskripsi)
            except ValueError:
                print("Jumlah harus berupa angka!")
        elif pilihan == '3':
            pengelola.lihat_saldo()
        elif pilihan == '4':
            pengelola.lihat_riwayat()
        elif pilihan == '5':
            print("Terima kasih telah menggunakan aplikasi!")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
