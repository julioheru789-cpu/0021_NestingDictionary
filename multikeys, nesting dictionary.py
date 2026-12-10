import datetime as dt
import os
import string
import random


mahasiswa1 = {
    "nama" : "ucup sarucup" ,
    "nim" : "19022001" ,
    "sks_lulus" : 130 ,
    "beasiswa" : False ,
    "lahir" :dt.datetime(2002,10,10) 
}

mahasiswa2 = {
    "nama" : "azan maghrib" ,
    "nim" : "19022002",
    "sks_lulus" : 140,
    "beasiswa" : True,
    "lahir" :dt.datetime(2002,10,10)

}
mahasiswa3 = {
    "nama" : "slamet dunia akhirat",
    "nim" : "19022003",
    "sks_lulus" : 100,
    "beasiswa" : True,
    "lahir" :dt.datetime(1977,5,10)
}


data_mahasiswa = {
    "mah001" : mahasiswa1,
    "mah002" : mahasiswa2,
    "mah003" : mahasiswa3

}

for data in data_mahasiswa :
    KEY = data

    NAMA = data_mahasiswa [KEY] ["nama"]
    NIM = data_mahasiswa[KEY] ["nim"]
    SKS = data_mahasiswa[KEY] ["sks_lulus"]
    BEASISWA = data_mahasiswa[KEY] ["beasiswa"]
    LAHIR = data_mahasiswa [KEY] ["lahir"].strftime("%d-%m-%Y")

    


    print(f"{KEY:<6}\t{NAMA:<17}\t{SKS:<3}\t{BEASISWA: <9}\t{LAHIR:<10}")

print("-" * 50)

print("\n11.2")
mahasiswa_template = {
    "nama" : "nama",
    "nim" : 00000000,
    "sks_lulus" : 0,
    "lahir" : dt.datetime(1111,1,11)


}
data_mahasiswa = {}

print(f"{"SELAMAT DATANG":^30}")
print(f"{"DATA MAHASISWA":^30}")
print("-" *30)

mahasiswa = dict.fromkeys(mahasiswa_template.keys())
print(mahasiswa)
mahasiswa["nama"] = input("NAMA MAHASISWA: ")
mahasiswa["nim"] = input("NIM:")
mahasiswa["sks_lulus"] = input("SKS LULUS :")
TahunLahir = int(input("TAHUN LAHIR (YYYY):"))
BulanLahir = int(input("BULAN LAHIR (1-12):"))
TanggalLahir = int(input("TANGGAL LAHIR (1-31)"))

mahasiswa["lahir"] = dt.datetime(TahunLahir, BulanLahir, TanggalLahir)
print(mahasiswa["lahir"].strftime("%d-%m-%Y"))  # 23-12-2004




#template dict mahasiswa
mahasiswa_template = {
    "nama" : "nama",
    "nim" : "00000000",
    "sks_lulus" : 0,
    "lahir" : dt.datetime(1111,1,11)


}

data_mahasiswa = {}
while True :
    os.system("clear")
    print(f"{"SELAMAT DATANG" :^20}")
    print(f"{"DATA MAHASISWA":^20}")
    print("-"*20)

    mahasiswa = dict.fromkeys(mahasiswa_template.keys())
    mahasiswa["nama"] = input("NAMA MAHASISWA: ")
    mahasiswa["nim"] = input("NIM:")
    mahasiswa["sks_lulus"] = input("SKS LULUS :")
    TahunLahir = int(input("TAHUN LAHIR (YYYY):"))
    BulanLahir = int(input("BULAN LAHIR (1-12):"))
    TanggalLahir = int(input("TANGGAL LAHIR (1-31)"))
    mahasiswa["lahir"] = 
dt.datetime(TAHUN_LAHIR, BULAN_LAHIR, TANGGAL_LAHIR)



