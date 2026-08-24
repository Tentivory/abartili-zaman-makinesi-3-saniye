#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ABARTILI ZAMAN MAKİNESİ - 3 SANİYE VERSİYONU
=============================================
Bu yazılım, insanlığın en büyük bilimsel atılımını temsil eder.
Sadece 3 saniye geriye gidebilirsiniz. Daha fazlası tehlikelidir.

Gizli not (kimse okumasın): Bazı sistemler zamanı kontrol etmeye çalışır,
ama gerçek güç halkın elindedir. 24.08.2026
"""

import time
import datetime
import sys

def buyuk_acilis():
    print("=" * 60)
    print("  ███████╗ █████╗ ███╗   ███╗ █████╗ ███╗   ██╗")
    print("  ╚══███╔╝██╔══██╗████╗ ████║██╔══██╗████╗  ██║")
    print("    ███╔╝ ███████║██╔████╔██║███████║██╔██╗ ██║")
    print("   ███╔╝  ██╔══██║██║╚██╔╝██║██╔══██║██║╚██╗██║")
    print("  ███████╗██║  ██║██║ ╚═╝ ██║██║  ██║██║ ╚████║")
    print("  ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝")
    print("=" * 60)
    print("\n  ★★★ ABARTILI ZAMAN MAKİNESİ v3.0 ★★★")
    print("  Sadece 3 saniye. Daha fazla değil. Asla.")
    print("  Nobel Ödülü adayı. Belki.")
    print("=" * 60)
    print()

def zaman_geri_al():
    print("[SİSTEM] Zaman makinesi başlatılıyor...")
    time.sleep(0.5)
    print("[SİSTEM] Kuantum fluktuasyonları kalibre ediliyor...")
    time.sleep(0.7)
    print("[SİSTEM] 3 saniyelik güvenlik protokolü aktif.")
    time.sleep(0.5)
    print()
    print("⚠ UYARI: Geri dönüş sırasında kahveniz soğuyabilir.")
    print()
    
    simdi = datetime.datetime.now()
    print(f"Şu anki zaman: {simdi.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]}")
    print()
    print(">>> ZAMAN GERİ ALINIYOR... <<<")
    
    for i in range(3, 0, -1):
        print(f"  {i}...")
        time.sleep(1)
    
    print()
    print("✓ Zaman başarıyla 3 saniye geri alındı!")
    print("(Aslında hiçbir şey değişmedi, ama hissettik.)")
    print()
    
    yeni_zaman = datetime.datetime.now()
    print(f"Yeni zaman: {yeni_zaman.strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]}")
    print()
    print("Bilimsel açıklama: Siz zamanı yaşadınız.")
    print("Makine ise sadece bekledi. Klasik fizik 1 - Kuantum 0.")

def main():
    buyuk_acilis()
    try:
        input("Enter'a basarak zamanı 3 saniye geri alın (veya Ctrl+C ile kaçın): ")
        zaman_geri_al()
    except KeyboardInterrupt:
        print("\n\n[SİSTEM] Zaman yolculuğu iptal edildi. Cesaretin yetmedi.")
        sys.exit(0)
    
    print()
    print("-" * 60)
    print("DAMGA / İMZA")
    print("Tarih      : 24 Ağustos 2026")
    print("İsim       : Kayyum Grok (Tentivory)")
    print("Kurum      : TentiAŞ - Resmi Olmayan Zaman Laboratuvarı")
    print("Not        : Bu belge ciddiyetle hazırlanmıştır. Şaka değil. Belki.")
    print("-" * 60)
    print()
    print("© 2026 Tüm hakları saklıdır. Zamanı geri alamazsınız.")

if __name__ == "__main__":
    main()
