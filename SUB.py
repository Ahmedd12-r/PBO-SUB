# Parent Class
class Employee:
    def __init__(self, nama, id_karyawan, gaji_pokok):
        self.nama = nama
        self.id_karyawan = id_karyawan
        self.gaji_pokok = gaji_pokok

    def tampilkan_info(self):
        return f"""
Nama : {self.nama}
ID : {self.id_karyawan}
Gaji Pokok : Rp{self.gaji_pokok}
"""


#Class Manager
class Manager(Employee):

    def __init__(self, nama, id_karyawan, gaji_pokok, bonus):
        super().__init__(nama,id_karyawan,gaji_pokok)
        self.bonus=bonus

    def hitung_gaji(self):
        return self.gaji_pokok+self.bonus

    def tampilkan_info(self):
        return super().tampilkan_info()+f"""
Bonus : Rp{self.bonus}
Total Gaji : Rp{self.hitung_gaji()}
"""


#Class Staff
class Staff(Employee):

    def __init__(self,nama,id_karyawan,gaji_pokok,lembur):
        super().__init__(nama,id_karyawan,gaji_pokok)
        self.lembur=lembur

    def hitung_gaji(self):
        return self.gaji_pokok+self.lembur

    def tampilkan_info(self):
        return super().tampilkan_info()+f"""
Lembur : Rp{self.lembur}
Total Gaji : Rp{self.hitung_gaji()}
"""


#Subtyping
pegawai = [
    Manager("Arrival",101,5000000,2000000),
    Staff("Ahmed",102,4000000,500000)
]

for p in pegawai:
    print(p.tampilkan_info())