from data import mahasiswa

class proses:
    def __init__(self):
        self.data = []

    def tambah(self, nama,nilai):
        self.data,append(mahasiswa(nama, nilai))
        