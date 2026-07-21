import sys
from opencage.geocoder import OpenCageGeocode

# 1. Masukkan API Key OpenCage Anda di bawah ini
# Dapatkan gratis dengan daftar di opencagedata.com
API_KEY = "8fcfbe7d2ae844678c0385ca3615e55c"

def cari_lokasi(nama_tempat):
    # Inisialisasi geocoder dengan API Key
    geocoder = OpenCageGeocode(API_KEY)
    
    print(f"\n[🔎] Sedang mencari data untuk: '{nama_tempat}'...")
    
    try:
        # Melakukan pencarian (Forward Geocoding)
        # Menambahkan parameter language='id' agar hasil alamat dalam Bahasa Indonesia
        hasil = geocoder.geocode(nama_tempat, language='id')
        
        if hasil:
            # Mengambil hasil pertama yang paling akurat
            lokasi_teratas = hasil[0]
            
            # Ekstraksi komponen data dari OpenCage API
            alamat_lengkap = lokasi_teratas['formatted']
            lat = lokasi_teratas['geometry']['lat']
            lng = lokasi_teratas['geometry']['lng']
            negara = lokasi_teratas['components'].get('country', 'Tidak diketahui')
            
            # Menampilkan hasil ke layar
            print("\n" + "="*40)
            print(" LOKASI BERHASIL DITEMUKAN ")
            print("="*40)
            print(f"📍 Alamat Lengkap : {alamat_lengkap}")
            print(f"🌍 Negara         : {negara}")
            print(f"🌐 Koordinat      : Lat {lat}, Lng {lng}")
            print(f"🗺️ Link Peta       : https://google.com{lat},{lng}")
            print("="*40 + "\n")
        else:
            print("\n❌ Maaf, lokasi tidak dapat ditemukan. Coba periksa ejaan Anda.")
            
    except Exception as error:
        print(f"\n⚠️ Terjadi error: {error}")
        print("Pastikan API Key Anda sudah benar dan Anda terhubung ke internet.")

# Fungsi utama untuk menjalankan tool di terminal
if __name__ == "__main__":
    print("=== TOOL PENCARI KOORDINAT OPENCAGE ===")
    
    while True:
        input_user = input("Masukkan nama tempat/alamat (atau ketik 'keluar'): ")
        
        if input_user.lower() == 'keluar':
            print("Terima kasih telah menggunakan tool ini!")
            sys.exit()
            
        if input_user.strip() == "":
            print("Input tidak boleh kosong!")
            continue
            
        cari_lokasi(input_user)
