import os
import time
import requests
from datetime import datetime
import phonenumbers
from phonenumbers import (
    geocoder, carrier, number_type, timezone,
    is_valid_number, is_possible_number,
    region_code_for_number,
    PhoneNumberFormat, format_number
)
from colorama import init, Fore
# Tambahkan ini di bagian atas kode Anda (di bawah import colorama)
from opencage.geocoder import OpenCageGeocode

# Masukkan API Key OpenCage Anda di sini
OPENCAGE_API_KEY = "8fcfbe7d2ae844678c0385ca3615e55c"
# ==========================================
# LAYER INTEGRASI OPENCAGE (Sambungan Kode Anda)
# ==========================================

def lacak_peta_opencage(lokasi_teks):
    """Mengubah teks wilayah dari phonenumbers menjadi koordinat peta."""
    if not lokasi_teks or lokasi_teks == "Unknown":
        return

    geocoder = OpenCageGeocode(OPENCAGE_API_KEY)
    try:
        # Mencari koordinat berdasarkan nama wilayah
        hasil = geocoder.geocode(lokasi_teks, language='id')
        
        # PERBAIKAN: Memastikan hasil ada dan mengambil indeks pertama [0]
        if hasil and len(hasil) > 0:
            lokasi_teratas = hasil[0]  # <--- Perbaikan di baris ini
            lat = lokasi_teratas['geometry']['lat']
            lng = lokasi_teratas['geometry']['lng']
            
            # Mencetak output dengan warna Cyan & Kuning
            print(Fore.CYAN + f"[+] Koordinat Wilayah : Lat {lat}, Lng {lng}")
            print(Fore.YELLOW + f"[+] Link Peta Digital  : https://google.com{lat},{lng}")
        else:
            print(Fore.RED + "[-] Lokasi tidak ditemukan di database OpenCage.")
            
    except Exception as e:
        print(Fore.RED + f"[-] Gagal memuat peta OpenCage: {e}")



def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def banner():
    print(Fore.GREEN + "=" * 60)
    print(Fore.CYAN + "  ____  _                      __  ___                 _   ")
    print(Fore.CYAN + " |  _ \| |__   ___  _ __   ___ \ \/ / |_ _ __ __ _  ___| |_ ")
    print(Fore.CYAN + " | |_) | '_ \ / _ \| '_ \ / _ \ \  /| __| '__/ _` |/ __| __|")
    print(Fore.CYAN + " |  __/| | | | (_) | | | |  __/ /  \| |_| | | (_| | (__| |_ ")
    print(Fore.CYAN + " |_|   |_| |_|\___/|_| |_|\___/_/\_\\__|_|  \__,_|\___|\__|")
    print(Fore.GREEN + "=" * 60)
    print(Fore.YELLOW + " PhoneXtract v3.0 + OpenCage Maps Integration")
    print(Fore.GREEN + "=" * 60 + "\n")


# ==========================================
# LOGIKA UTAMA APLIKASI (MAIN PROGRAM)
# ==========================================

if __name__ == "__main__":
    init(autoreset=True)
    clear_screen()
    banner()
    
    # Input nomor HP dari user (Gunakan format internasional, contoh: +62812345678)
    nomor_input = input(Fore.YELLOW + "Masukkan Nomor Telepon (Contoh: +6281xxxxxx): ")
    
    if not nomor_input.strip():
        print(Fore.RED + "[-] Nomor tidak boleh kosong!")
        exit()
        
    try:
        # Membaca format nomor telepon
        parsed_number = phonenumbers.parse(nomor_input, None)
        
        # 1. Validasi Nomor
        if not phonenumbers.is_valid_number(parsed_number):
            print(Fore.RED + "[-] Nomor telepon tidak valid!")
            exit()
            
        print(Fore.GREEN + "\n[+] Hasil Analisis Struktur Nomor:")
        
        # 2. Ambil Info Provider (Carrier)
        provider = carrier.name_for_number(parsed_number, "id")
        print(Fore.WHITE + f"[-] Provider/Operator : {provider if provider else 'Tidak Terdeteksi'}")
        
        # 3. Ambil Info Zona Waktu (Timezone)
        zona_waktu = timezone.time_zones_for_number(parsed_number)
        print(Fore.WHITE + f"[-] Zona Waktu        : {', '.join(zona_waktu)}")
        
        # 4. Ambil Info Wilayah/Lokasi Kasar
        wilayah = geocoder.description_for_number(parsed_number, "id")
        print(Fore.GREEN + f"[+] Wilayah Deteksi   : {wilayah if wilayah else 'Unknown'}")
        
        # 5. KONEKSI KE LAYER OPENCAGE MAPS
        # Mengirim teks wilayah hasil deteksi di atas ke API OpenCage
        lacak_peta_opencage(wilayah)
        
        print(Fore.GREEN + "\n" + "=" * 60)
        print(Fore.YELLOW + " Pencarian Selesai ")
        print(Fore.GREEN + "=" * 60)
        
    except Exception as error:
        print(Fore.RED + f"[-] Terjadi kesalahan sistem: {error}")
