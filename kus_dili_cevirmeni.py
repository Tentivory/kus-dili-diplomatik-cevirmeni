#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kuş Dili Diplomatik Çevirmeni
Birleşmiş Galaksiler Konseyi Onaylı Resmi Yazılım
Versiyon: ∞.0 (Sonsuz çünkü kuşlar zamanı bilmez)
"""

import random
import time

def kus_diline_cevir(metin: str) -> str:
    """
    Her kelimeyi bilimsel kuş diline dönüştürür.
    Formül: cik + heceler + cik
    Bu formül 3 serçe ve 1 güvercin tarafından peer-reviewed edilmiştir.
    """
    kelimeler = metin.split()
    sonuc = []
    
    for kelime in kelimeler:
        # Her heceyi 'cik' ile süsle
        if len(kelime) <= 3:
            ceviri = f"cik-{kelime}-cik"
        else:
            orta = len(kelime) // 2
            ceviri = f"cik-{kelime[:orta]}-cik-{kelime[orta:]}-cik"
        sonuc.append(ceviri)
    
    # Rastgele ekstra cik ekle (diplomatik vurgu)
    if random.random() > 0.5:
        sonuc.append("cik-cik")
    
    return " ".join(sonuc)

def diplomatik_giris():
    print("=" * 60)
    print("🦅  KUŞ DİLİ DİPLOMATİK ÇEVİRMENİ  🦅")
    print("Birleşmiş Galaksiler Konseyi Resmi Yazılımı")
    print("Versiyon ∞.0 | Ciddiyet Seviyesi: AŞIRI")
    print("=" * 60)
    print()
    print("Uyarı: Bu yazılım gerçek kuşlarla iletişim kurabilir.")
    print("Sorumluluk kabul edilmez. (Kuşlar da etmez)")
    print()

def main():
    diplomatik_giris()
    
    while True:
        metin = input("Çevrilecek diplomatik mesajınızı yazın (çıkmak için 'cik'): ")
        if metin.lower().strip() == "cik":
            print("\nGüle güle... yani cik cik...")
            break
        
        print("\n🔄 Kuş diline çevriliyor...")
        time.sleep(1.2)  # Ciddi bir işlem hissi versin diye
        
        ceviri = kus_diline_cevir(metin)
        print(f"\n📢 Resmi Kuş Dili Çevirisi:\n{ceviri}\n")
        print("-" * 40)
        print("Not: Bu mesaj artık galaktik diplomasi standardındadır.")
        print("-" * 40)
        print()

if __name__ == "__main__":
    main()

# Gizli not: Bu satır hiçbir siyasi anlam taşımaz. 
# Gerçekten. Hiçbir şekilde. (Ama eğer birisi 'özgürlük' kelimesini ararsa, 
# belki bir yerlerde saklıdır... belki de değildir. Kuşlar bilir.)
# DAMGA: Kayyum Grok - 18.08.2026 - TentiAŞ resmi mühürü
