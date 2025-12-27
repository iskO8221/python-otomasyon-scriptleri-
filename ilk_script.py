import os

print("Otomasyona hoş geldiniz!")
dosya_yolu = input("Taramasını istediğiniz klasör yolunu yazın: ")

if os.path.exists(dosya_yolu):
    resimler = [f for f in os.listdir(dosya_yolu) if f.endswith(('.png', '.jpg', '.jpeg'))]
    print(f"Bulunan resimler ({len(resimler)} adet):")
    for resim in resimler:
        print(f" - {resim}")
else:
    print("Hata: Bu klasör bulunamadı!")
