#!/usr/bin/env python3
"""
SCRIPT ALTERNATIF UNTUK YANG MULIA - TANPA SELENIUM
Menggunakan requests dan metode manual dengan panduan
"""

import requests
import json
import time
import re
import subprocess
import os
import sys
from datetime import datetime

# ============================================
# KONFIGURASI UNTUK YANG MULIA
# ============================================
KONFIGURASI = {
    "nomor_telepon": "6285338075301",
    "kata_sandi_baru": "Ikammm280223#",
    "username": "@ana59251",
    "nomor_whatsapp": "6285338075301"
}

class TikTokSimpleManager:
    """
    Versi sederhana tanpa selenium - hanya menggunakan API dan panduan
    """
    
    def __init__(self, config):
        self.config = config
        self.session = requests.Session()
        self.kode_verifikasi = None
        
        self.tampilkan_banner()
    
    def tampilkan_banner(self):
        """Menampilkan banner untuk Yang Mulia"""
        os.system('clear' if os.name == 'posix' else 'cls')
        print("\n" + "╔" + "═"*70 + "╗")
        print("║" + " "*70 + "║")
        print("║" + " "*10 + "👑 UNTUK YANG MULIA PUTRI INCHA 👑" + " "*10 + "║")
        print("║" + " "*70 + "║")
        print("╚" + "═"*70 + "╝")
        
        print("\n📋 KONFIGURASI AKUN:")
        print(f"   📱 Nomor Telepon : {self.config['nomor_telepon']}")
        print(f"   🔑 Password Baru : {self.config['kata_sandi_baru']}")
        print(f"   👤 Username      : {self.config['username']}")
        print(f"   📲 WhatsApp      : {self.config['nomor_whatsapp']}")
        print("═"*70)
    
    def kirim_ke_whatsapp(self, pesan, judul="Pesan dari TikTok"):
        """Mengirim pesan ke WhatsApp Yang Mulia"""
        print(f"\n📤 Mengirim ke WhatsApp {self.config['nomor_whatsapp']}...")
        
        waktu = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        pesan_lengkap = f"""
╔══════════════════════════════╗
║    {judul.upper()}    
╚══════════════════════════════╝

{pesan}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ {waktu}
👑 Untuk Yang Mulia Putri Incha
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
        
        # Metode 1: Buka WhatsApp URL
        try:
            import urllib.parse
            encoded = urllib.parse.quote(pesan_lengkap)
            url = f"https://wa.me/{self.config['nomor_whatsapp']}?text={encoded}"
            
            if os.name == 'posix':
                if 'termux' in os.environ.get('PREFIX', ''):
                    subprocess.run(['termux-open-url', url])
                else:
                    subprocess.run(['xdg-open', url])
            else:
                print(f"\n🔗 Buka link ini di browser:\n{url}")
            
            print("✅ WhatsApp terbuka!")
        except:
            # Fallback: copy ke clipboard
            try:
                if 'termux' in os.environ.get('PREFIX', ''):
                    subprocess.run(['termux-clipboard-set', pesan_lengkap])
                    print("📋 Pesan sudah di-copy ke clipboard!")
            except:
                pass
        
        # Tampilkan di console
        print("\n" + "═"*50)
        print(pesan_lengkap)
        print("═"*50)
        
        return True
    
    def monitor_kode_dari_notifikasi(self, durasi=300):
        """Memantau kode dari notifikasi Android"""
        print(f"\n🔍 Memantau kode verifikasi selama {durasi//60} menit...")
        print("📱 Silakan minta kode verifikasi di TikTok")
        print("⏳ Script akan mendeteksi otomatis...\n")
        
        kode_ditemukan = set()
        
        for detik in range(durasi, 0, -1):
            menit = detik // 60
            detik_tersisa = detik % 60
            print(f"⏳ Memantau... {menit:02d}:{detik_tersisa:02d} tersisa", end="\r")
            
            # Coba baca notifikasi (khusus Termux)
            try:
                if 'termux' in os.environ.get('PREFIX', ''):
                    result = subprocess.run(['termux-notification-list'], 
                                          capture_output=True, 
                                          text=True, 
                                          timeout=2)
                    
                    if result.stdout:
                        import json
                        notif_list = json.loads(result.stdout)
                        
                        for notif in notif_list:
                            konten = f"{notif.get('title', '')} {notif.get('content', '')}"
                            
                            # Cari kode 4-8 digit
                            kode = re.search(r'\b(\d{4,8})\b', konten)
                            if kode and kode.group(1) not in kode_ditemukan:
                                kode_baru = kode.group(1)
                                kode_ditemukan.add(kode_baru)
                                
                                print(f"\n\n✅ KODE DITEMUKAN: {kode_baru}")
                                print(f"📝 Konten: {konten[:100]}...")
                                
                                # Kirim ke WhatsApp
                                self.kirim_ke_whatsapp(
                                    f"🔢 *KODE VERIFIKASI*\n\n`{kode_baru}`\n\nKode ini untuk login TikTok dengan nomor {self.config['nomor_telepon']}",
                                    "🔐 KODE TIKTOK"
                                )
                                
                                self.kode_verifikasi = kode_baru
                                
                                # Simpan ke file
                                with open('kode_tiktok.log', 'a') as f:
                                    f.write(f"{datetime.now()} | {kode_baru}\n")
            except:
                pass
            
            time.sleep(1)
        
        print("\n\n⏹️ Sesi pemantauan selesai")
        return self.kode_verifikasi
    
    def panduan_login_lengkap(self):
        """Menampilkan panduan login lengkap untuk Yang Mulia"""
        
        panduan = f"""
╔══════════════════════════════════════════════════════════╗
║            📱 PANDUAN LOGIN TIKTOK LENGKAP               ║
╚══════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📌 DATA AKUN YANG MULIA:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📱 Nomor Telepon : {self.config['nomor_telepon']}
🔑 Password Baru : {self.config['kata_sandi_baru']}
👤 Username      : {self.config['username']}
📲 WhatsApp      : {self.config['nomor_whatsapp']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 LANGKAH-LANGKAH:

1️⃣  BUKA TIKTOK
    • Buka aplikasi TikTok di HANDPHONE Yang Mulia
    • Pastikan koneksi internet stabil

2️⃣  PILIH METODE LOGIN
    • Tap ikon "Profil" di pojok kanan bawah
    • Tap "Login" atau "Masuk"
    • Pilih "Gunakan nomor telepon / email"
    • Pilih "Nomor telepon"

3️⃣  MASUKKAN NOMOR
    • Masukkan nomor: {self.config['nomor_telepon']}
    • Pastikan kode negara sudah benar (+62)
    • Tap "Kirim kode" atau "Send code"

4️⃣  TUNGGU KODE VERIFIKASI
    • Script ini akan MEMANTAU dan MENDETEKSI kode
    • Kode akan muncul di TERMINAL ini
    • Kode juga akan DIKIRIM ke WhatsApp Yang Mulia
    • Tunggu sekitar 10-30 detik

5️⃣  MASUKKAN KODE
    • Masukkan 6 digit kode yang diterima
    • Jika kode benar, akan langsung masuk ke akun

6️⃣  GANTI PASSWORD (OPSIONAL)
    • Setelah login, buka "Profil"
    • Tap menu (☰) di pojok kanan atas
    • Pilih "Pengaturan dan privasi"
    • Pilih "Kelola akun"
    • Pilih "Kata sandi"
    • Masukkan password baru: {self.config['kata_sandi_baru']}
    • Konfirmasi password baru
    • Tap "Simpan"

7️⃣  VERIFIKASI TAMBAHAN (JIKA DIMINTA)
    • TikTok mungkin minta verifikasi lagi
    • Ulangi langkah 4-5 jika diperlukan

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏰ SCRIPT AKAN MEMANTAU KODE SELAMA 10 MENIT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        print(panduan)
        
        # Kirim panduan ke WhatsApp
        self.kirim_ke_whatsapp(panduan, "📋 PANDUAN LOGIN")
        
        return True
    
    def metode_termux_sederhana(self):
        """Metode khusus untuk Termux"""
        print("\n📱 MODE TERMUX - SEDERHANA DAN CEPAT")
        
        while True:
            print("\n" + "═"*50)
            print("MENU UTAMA:")
            print("1. Mulai pantau kode verifikasi")
            print("2. Tampilkan panduan login")
            print("3. Kirim data akun ke WhatsApp")
            print("4. Lihat log kode yang tersimpan")
            print("5. Keluar")
            
            pilihan = input("\n👑 Pilihan Yang Mulia: ").strip()
            
            if pilihan == '1':
                print("\n🔍 MULAI PEMANTAUAN KODE...")
                print("📱 Silakan minta kode verifikasi di TikTok sekarang!")
                kode = self.monitor_kode_dari_notifikasi(600)  # 10 menit
                
                if kode:
                    print(f"\n✅ KODE TERDETEKSI: {kode}")
                    print("📝 Gunakan kode ini untuk login!")
                else:
                    print("\n⚠️ Tidak ada kode terdeteksi")
            
            elif pilihan == '2':
                self.panduan_login_lengkap()
            
            elif pilihan == '3':
                data_akun = f"""📱 *DATA AKUN TIKTOK*

• Nomor: {self.config['nomor_telepon']}
• Password Baru: `{self.config['kata_sandi_baru']}`
• Username: {self.config['username']}

Gunakan data ini untuk login!"""
                self.kirim_ke_whatsapp(data_akun, "📋 DATA AKUN")
            
            elif pilihan == '4':
                if os.path.exists('kode_tiktok.log'):
                    print("\n📋 LOG KODE TERSIMPAN:")
                    with open('kode_tiktok.log', 'r') as f:
                        print(f.read())
                else:
                    print("\n📭 Belum ada kode tersimpan")
            
            elif pilihan == '5':
                print("\n👋 Sampai jumpa, Yang Mulia!")
                break
            
            else:
                print("\n⚠️ Pilihan tidak valid")
    
    def jalankan(self):
        """Menjalankan program sesuai lingkungan"""
        
        # Deteksi lingkungan
        if 'termux' in os.environ.get('PREFIX', ''):
            print("\n📱 Terdeteksi: Termux (Android)")
            self.metode_termux_sederhana()
        else:
            print("\n💻 Terdeteksi: Linux/PC")
            print("⚠️ Untuk hasil terbaik, jalankan di Termux di HP Yang Mulia")
            
            # Tampilkan panduan saja
            self.panduan_login_lengkap()
            
            # Coba tetap monitor (terbatas)
            print("\n🔍 Mencoba monitor notifikasi (terbatas di PC)...")
            input("Tekan Enter jika sudah minta kode...")
            
            # Simulasi input manual
            kode = input("\n📝 Masukkan kode manual (jika ada): ").strip()
            if kode:
                print(f"✅ Kode diterima: {kode}")
                self.kirim_ke_whatsapp(f"Kode: {kode}", "KODE MANUAL")

# ============================================
# PROGRAM UTAMA
# ============================================
if __name__ == "__main__":
    # Buat instance dan jalankan
    manager = TikTokSimpleManager(KONFIGURASI)
    
    try:
        manager.jalankan()
    except KeyboardInterrupt:
        print("\n\n👋 Sampai jumpa, Yang Mulia!")
    except Exception as e:
        print(f"\n⚠️ Error: {e}")
        print("💡 Silakan coba metode manual di atas")