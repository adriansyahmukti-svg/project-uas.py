class view:
    def tampil(self, data):
        print("\nNama\tNilai\tStatus")
        for m in data:
            print(f"{m.nama}\t{m.nilai}\t{m.status()}")
            