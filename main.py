import random
import time
import numpy as np


random.seed(1220505061)
n = 10**5
veri_seti = [random.randint(0, 1000000) for _ in range(n)]


def sart_saglaniyor_mu(sayi):
    return sayi % 7 == 3


m = sum(1 for x in veri_seti if sart_saglaniyor_mu(x))
p = m / n
teorik_beklenen_adim = 1 / p if p > 0 else 0

def las_vegas_bul():
    adim_sayisi = 0
    while True:
        adim_sayisi += 1
        rastgele_indis = random.randint(0, n - 1)
        secilen_eleman = veri_seti[rastgele_indis]

        if sart_saglaniyor_mu(secilen_eleman):
            return adim_sayisi

print("Deney başlatılıyor, lütfen bekleyin...")
deney_sonuclari = []

for i in range(100):
    sonuc = las_vegas_bul()
    deney_sonuclari.append(sonuc)


ortalama_adim = np.mean(deney_sonuclari)
standart_sapma = np.std(deney_sonuclari)

print("\n--- ANALİZ SONUÇLARI ---")
print(f"Teorik Beklenen Adım Sayısı (E[X]): {teorik_beklenen_adim:.2f}")
print(f"100 Deney Ortalaması: {ortalama_adim:.2f}")
print(f"Zaman Analizi (Standart Sapma): {standart_sapma:.2f}")
print("------------------------")