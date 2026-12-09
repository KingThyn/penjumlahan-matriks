
#========================
# Penjumlahan Matriks 3x3
#========================
import numpy as np
import pandas as pd

print("====================================================")
print("                   Data Kelompok                    ")
print("====================================================")
Data_kelompok = pd.DataFrame({
    "Nama Anggota": ["Lutfi Muzaky Arif", "Alexa Nurmala Kristono", "Athala Khansa Miraj", "Akbar Fhadilla", "Bagas Yusdhya Hidayat"],
    "NIM": ["19261063", "19261242", "19260970", "19261066", "19261317"]
})
Data_kelompok.index = ["1", "2", "3", "4", "5"]
print(Data_kelompok)
print()

#Program Utama
#Ini array/matriks pertama
print("Penjumlahan Matriks ordo 3x3 dengan library Numpy")
print("====================================================")
print("                    Matriks 3x3                     ")
print("====================================================")
Array1  = np.array([[11,22,33],[34,78,12],[21,89,90]])
print("Ini adalah Matriks Pertama : " )
print(Array1)

#Ini adalah array/matriks kedua
Array2  = np.array([[33,12,23],[39,28,92],[10,90,20]])
print("Ini adalah Matriks Kedua : " )
print(Array2)

#Proses operasi penjumlahan matriks menggunakan numpy
Penjumlahan_MatriksAB = Array1 + Array2
print("Hasil Penjumlahan Matriks 1 dan 2")
print(Penjumlahan_MatriksAB)

print("Program Diketik Manual bukan dari AI")