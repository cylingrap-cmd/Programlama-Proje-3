import re

# Harf sırasını belirlemek için alfabe
TR = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

def turkce_buyuk_harf(kelime):
    # Python'un upper() metodu Türkçede sorun çıkardığı için elle çeviriyoruz
    eslesme = {'i': 'İ', 'ı': 'I', 'ç': 'Ç', 'ğ': 'Ğ', 'ö': 'Ö', 'ş': 'Ş', 'ü': 'Ü'}
    for kucuk, buyuk in eslesme.items():
        kelime = kelime.replace(kucuk, buyuk)
    return kelime.upper()

def harf_sirasi_bul(karakter):
    # Harfin alfabedeki sırasını bul
    if karakter in TR:
        return TR.index(karakter)
    return -1

class KelimeDugumu:
    def __init__(self, kelime, sayi=1):
        self.kelime = kelime  
        self.sayi = sayi      

    def __repr__(self):
        return f"{self.kelime} ({self.sayi})"

def oncelik_karsilastir(dugum_a, dugum_b):
    # 1. kural: İlk harf A'dan Z'ye
    # 2. kural: Sayı büyükten küçüğe
    harf_a = dugum_a.kelime[0] if dugum_a.kelime else ''
    harf_b = dugum_b.kelime[0] if dugum_b.kelime else ''

    sira_a = harf_sirasi_bul(harf_a)
    sira_b = harf_sirasi_bul(harf_b)

    # İlk harfler farklıysa
    if sira_a != sira_b:
        return sira_a < sira_b

    # İlk harfler aynıysa sayıya bak
    if dugum_a.sayi != dugum_b.sayi:
        return dugum_a.sayi > dugum_b.sayi

    return False

class KelimeHeap:
    def __init__(self):
        self.heap = []  

    def kelime_bul(self, kelime):
        # Heap içinde kelime arama
        for i in range(len(self.heap)):
            if self.heap[i].kelime == kelime:
                return i
        return -1

    def ekle_veya_guncelle(self, kelime):
        # Varsa sayısını artır, yoksa yeni ekle
        indeks = self.kelime_bul(kelime)

        if indeks != -1:
            self.heap[indeks].sayi += 1
            self.yukari_duzelt(indeks)
        else:
            yeni_dugum = KelimeDugumu(kelime, 1)
            self.heap.append(yeni_dugum)
            self.yukari_duzelt(len(self.heap) - 1)

    def yukari_duzelt(self, indeks):
        # Ebeveynden öncelikliyse yer değiştir
        while indeks > 0:
            ebeveyn = (indeks - 1) // 2
            if oncelik_karsilastir(self.heap[indeks], self.heap[ebeveyn]):
                self.heap[indeks], self.heap[ebeveyn] = self.heap[ebeveyn], self.heap[indeks]
                indeks = ebeveyn
            else:
                break

    def kok_cikar(self):
        # En öncelikli elemanı çıkar
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        kok = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.asagi_duzelt(0)
        return kok

    def asagi_duzelt(self, indeks):
        # Aşağı doğru yer değiştirerek heap kuralını koru
        boyut = len(self.heap)

        while 2 * indeks + 1 < boyut:
            sol = 2 * indeks + 1
            sag = 2 * indeks + 2
            en_oncelikli = indeks

            if oncelik_karsilastir(self.heap[sol], self.heap[en_oncelikli]):
                en_oncelikli = sol

            if sag < boyut and oncelik_karsilastir(self.heap[sag], self.heap[en_oncelikli]):
                en_oncelikli = sag

            if en_oncelikli != indeks:
                self.heap[indeks], self.heap[en_oncelikli] = self.heap[en_oncelikli], self.heap[indeks]
                indeks = en_oncelikli
            else:
                break

    def __repr__(self):
        return "[" + ", ".join(repr(dugum) for dugum in self.heap) + "]"

def dosyadan_kelimeleri_oku(dosya_yolu):
    # Dosyayı oku ve kelimeleri bul
    try:
        with open(dosya_yolu, 'r', encoding='utf-8') as dosya:
            metin = dosya.read()
    except UnicodeDecodeError:
        try:
            with open(dosya_yolu, 'r', encoding='iso-8859-9') as dosya:
                metin = dosya.read()
        except:
            return []
    except:
        print("Dosya bulunamadı!")
        return []

    # Sadece harfleri al
    return re.findall(r'[a-zA-ZçÇğĞıIİöÖşŞüÜ]+', metin)

def main():
    dosya_yolu = input("Okunacak .txt dosyasının yolunu giriniz: ").strip()
    kelimeler = dosyadan_kelimeleri_oku(dosya_yolu)

    if not kelimeler:
        print("Kelime bulunamadı.")
        return

    heap = KelimeHeap()

    print("\n--- Adım Adım Heap Durumu ---")
    adim = 1
    for ham_kelime in kelimeler:
        buyuk_kelime = turkce_buyuk_harf(ham_kelime)

        if not buyuk_kelime:
            continue

        heap.ekle_veya_guncelle(buyuk_kelime)
        print(f"Adım {adim}: '{buyuk_kelime}' eklendi.")
        print(f"Heap: {heap}\n")
        adim += 1

    print("--- Sıralı Çıktı ---")
    sira = 1
    while len(heap.heap) > 0:
        dugum = heap.kok_cikar()
        print(f"{sira}. {dugum.kelime}: {dugum.sayi}")
        sira += 1

if __name__ == '__main__':
    main()
