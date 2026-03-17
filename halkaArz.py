fiyat = float(input("Halka arz fiyatını giriniz :"))
lotsayisi = int(input("Lot sayısını giriniz :"))
gun = int(input("Hesaplanacak gün sayısnı giriniz :"))
gun1=1
ilkfiyat=fiyat
sermaye=ilkfiyat*lotsayisi

print("-----------------------------------")
KIRMIZI = '\033[91m'
YESIL = '\033[32m'
SIFIRLA = '\033[0m'

while gun1<=gun:

    fiyat = (fiyat*0.10)+ fiyat
    hisseDegeri = fiyat*lotsayisi
    kar = hisseDegeri-sermaye
    yuzde = (fiyat*100/ilkfiyat)-100


    print(f"{KIRMIZI}{gun1}.Tavan Serisi{SIFIRLA}")
    print(f"Hisse fiyatı:{YESIL}{"%.2f"%fiyat} {SIFIRLA}")
    print(f"Hissenin değeri:{YESIL}{"%.2f"%hisseDegeri}{SIFIRLA}")
    print(f"Toplam Kazanç :{YESIL}{"%.2f"%kar}{SIFIRLA}")
    print(f"Yüzdelik artış :{YESIL}%{"%.0f"%yuzde}{SIFIRLA}")
    print("-----------------------------------")
    gun1=gun1+1