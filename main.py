import cv2
import numpy as np
import face_recognition
import os
import sys

# Windows'ta çalışırken hata olursa pencere hemen kapanmasın diye bir fonksiyon
def hata_ve_cikis(mesaj):
    print(f"\n!!! HATA: {mesaj} !!!")
    input("Çıkmak için Enter tuşuna basın...") # İşte fren burası
    sys.exit()

# 1. AYARLAR
dosya_yolu = 'fotograflar'
resimler = []
isimler = []

print("------------------------------------------------")
print("SİSTEM BAŞLATILIYOR: Yüzler Öğreniliyor...")
print("Lütfen bekleyin, fotoğraflar analiz ediliyor.")
print("------------------------------------------------")

# 2. KLASÖR KONTROLÜ
if not os.path.exists(dosya_yolu):
    hata_ve_cikis(f"'{dosya_yolu}' klasörü bulunamadı! Programın yanına bu klasörü koymalısınız.")

dosya_listesi = os.listdir(dosya_yolu)
if not dosya_listesi:
    hata_ve_cikis(f"'{dosya_yolu}' klasörü boş! İçine fotoğraf atın.")

for dosya in dosya_listesi:
    if not dosya.lower().endswith(('.png', '.jpg', '.jpeg')):
        continue
        
    img_anlik = cv2.imread(f'{dosya_yolu}/{dosya}')
    
    if img_anlik is None:
        print(f"Uyarı: {dosya} okunamadı, atlanıyor.")
        continue

    resimler.append(img_anlik)
    isimler.append(os.path.splitext(dosya)[0])

if len(resimler) == 0:
    hata_ve_cikis("Hiçbir geçerli fotoğraf bulunamadı!")

print(f"Bulunan Kişiler: {isimler}")

# 3. YÜZLERİ KODLAMA
def yüzleri_kodla(resim_listesi):
    kod_listesi = []
    for img in resim_listesi:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        try:
            kod = face_recognition.face_encodings(img)[0]
            kod_listesi.append(kod)
        except IndexError:
            print("Uyarı: Bir fotoğrafta yüz bulunamadı!")
    return kod_listesi

try:
    bilinen_yuz_kodlari = yüzleri_kodla(resimler)
except Exception as e:
    hata_ve_cikis(f"Yüz işleme hatası: {e}")

print(f"Tamamlandı! {len(bilinen_yuz_kodlari)} kişi hafızaya alındı.")
print("Kamera açılıyor... (Durdurmak için 'q' basın)")

# 4. KAMERA
try:
    kamera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not kamera.isOpened():
         hata_ve_cikis("Kamera açılamadı! Başka bir program kullanıyor olabilir.")
except Exception as e:
    hata_ve_cikis(f"Kamera hatası: {e}")

while True:
    basarili_mi, kare = kamera.read()
    if not basarili_mi:
        continue

    kucuk_kare = cv2.resize(kare, (0, 0), fx=0.25, fy=0.25)
    rgb_kucuk_kare = cv2.cvtColor(kucuk_kare, cv2.COLOR_BGR2RGB)

    # Hata ihtimaline karşı burayı da try-catch içine alalım
    try:
        kamera_yuz_konumlari = face_recognition.face_locations(rgb_kucuk_kare)
        kamera_yuz_kodlari = face_recognition.face_encodings(rgb_kucuk_kare, kamera_yuz_konumlari)
    except Exception as e:
        print(e)
        continue

    for yuz_kodu, yuz_lokasyonu in zip(kamera_yuz_kodlari, kamera_yuz_konumlari):
        eslesmeler = face_recognition.compare_faces(bilinen_yuz_kodlari, yuz_kodu)
        yuz_mesafeleri = face_recognition.face_distance(bilinen_yuz_kodlari, yuz_kodu)
        
        en_iyi_eslesme_indeksi = np.argmin(yuz_mesafeleri)
        
        isim = "Bilinmiyor"
        renk = (0, 0, 255)

        if eslesmeler[en_iyi_eslesme_indeksi]:
            isim = isimler[en_iyi_eslesme_indeksi]
            renk = (0, 255, 0)
        
        y1, x2, y2, x1 = yuz_lokasyonu
        y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4
        
        cv2.rectangle(kare, (x1, y1), (x2, y2), renk, 2)
        cv2.rectangle(kare, (x1, y2-35), (x2, y2), renk, cv2.FILLED)
        cv2.putText(kare, isim, (x1+6, y2-6), cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 255, 255), 1)

    cv2.imshow('STDET - Aile Takip Sistemi', kare)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

kamera.release()
cv2.destroyAllWindows()