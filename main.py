# print adalah fungsi untuk menampilkan output ke layar
print('halo kita coba buat program sederhana')
# input adalah fungsi untuk mengambil input dari user
# nama adalah variabel untuk menyimpan input dari user
# variabel adalah tempat untuk menyimpan data
nama = input('masukkan nama kamu: ')
# variabel bisa juga menyimpan angka, boolean, list, dll contoh:
umur = 20 # ini adalah variabel untuk menyimpan umur

# string adalah tipe data untuk menyimpan teks
print('halo', nama, 'selamat datang di dunia pemrograman python!')
# kita akan buaat tebak angka dengan random dan logika sederhana

# import adalah keyword untuk mengimpor modul atau library yang dibutuhkan dalam program
#  random adalah modul untuk menghasilkan angka acak
import random

angka_rahasia = random.randint(1, 3) # randint (randomintegral)adalah fungsi untuk menghasilkan angka acak antara 1 dan 3
tebak = int(input('tebak angka antara 1-3: '))

if tebak == angka_rahasia:
    print('selamat! kamu menebak angka dengan benar.')
else:
    print('maaf, kamu salah. angka yang benar adalah:', angka_rahasia)
    print(f'coba lagi ya.. {nama}!')
