import lib as arayüz

def VeritabaniHazirlama():
    try:
        ilk_kurulum = arayüz.VT_olustur()
        ilk_kurulum.tablolariOlustur()
        ilk_kurulum.verileriGir()
        ilk_kurulum.baglantiyiKapat()
    except:
        print("\n\nHata var\n\n")


def ana_menu():

    
    
    while True:
        print("\n\n", "*" * 50)
        print("0 - Veritabanı Hazırlama")
        print("1 - Ürün İşlemleri")
        print("2 - Müşteri işlemleri")
        print("3 - Personel işelmleri")
        print("4 - Sipariş işlemleri için")
        print("E - Çıkış")

        secim = input("Kullanmak istediğiniz menüyü seçiniz: ").strip().upper()

        if secim == "0":
            VeritabaniHazirlama()
        elif secim == "1":
            urunler_menu()  
        elif secim=="2":
            musteriler_menu()  
        elif secim=="3":
            personel_menu()  
        elif secim=="4":
            siparis_menu()    
        elif secim == "E":
            print("Uygulama sonlandırıldı.\n")
            break
        else:
            print("Geçersiz seçim. Tekrar deneyin.")


def urunler_menu():
    
    

    while True:
        urunler=arayüz.Urunler_Tablom()
        print("\nÜrün İşlemleri Menüsü")
        print("1 - Veri Ekle")
        print("2 - Tüm Verileri Sil")
        print("3 - Ürün Bilgilerini Güncelleme")
        print("4 - İstenilen Veriyi Silme")
        print("5 - Tüm verileri getir")
        print("6 - İstenilen verileri getir")
        print("7 - Bağlantıyı kes")
        print("A - Ana Menüye Dön")

        alt_secim = input("Kullanmak istediğiniz menüyü seçiniz: ").strip().upper()

        if alt_secim == "1":
            urunler.veriEkle()
        elif alt_secim=="2":
            urunler.Tümverileri_Sil()  
        elif alt_secim=="3":
            urunler.urunler_BilgileriniGüncelle()
        elif alt_secim=="4":
            urunler.istenilen_veriyi_Sil()           
        elif alt_secim == "5":
            urunler.tümVerileriGetir()
        elif alt_secim=="6":
            urunler.istenilenUrunVerileriniGetir()
        elif alt_secim=="7":
            urunler.bağlantıyıKes()         
          
        elif alt_secim == "A":
            print("Ana menüye dönülüyor...\n")
            break
        else:
            print("Geçersiz seçim. Tekrar deneyin.")



           

def musteriler_menu():
    Musteriler=arayüz.Musteriler_Tablom()
    while True:
        print("\nMüşteri İşlemleri Menüsü")
        print("1 - Veri Ekle")
        print("2 - Tüm Verileri Sil")
        print("3 - Ürün Bilgilerini Güncelleme")
        print("4 - İstenilen Veriyi Silme")
        print("5 - Tüm verileri getir")
        print("6 - İstenilen verileri getir")
        print("7 - Bağlantıyı kes")
        print("A - Ana Menüye Dön")

        alt_secim = input("Kullanmak istediğiniz menüyü seçiniz: ").strip().upper()

        if alt_secim == "1":
            Musteriler.musteri_veriEkle()
        elif alt_secim=="2":
            Musteriler.Tümverileri_Sil()  
        elif alt_secim=="3":
            Musteriler.Musteriler_BilgileriniGüncelle()
        elif alt_secim=="4":
            Musteriler.musteriler_Sil()           
        elif alt_secim == "5":
            Musteriler.tümVerileriGetir()
        elif alt_secim=="6":
            Musteriler.istenilenVerileriGetir()
        elif alt_secim=="7":
            Musteriler.bağlantıyıKes()         
          
        elif alt_secim == "A":
            print("Ana menüye dönülüyor...\n")
            break
        else:
            print("Geçersiz seçim. Tekrar deneyin.")


def personel_menu():
     personel=arayüz.Personel_Tablom()
     while True:
        print("\nPersonel İşlemleri Menüsü")
        print("1 - Veri Ekle")
        print("2 - Tüm Verileri Sil")
        print("3 - Ürün Bilgilerini Güncelleme")
        print("4 - İstenilen Veriyi Silme")
        print("5 - Tüm verileri getir")
        print("6 - İstenilen verileri getir")
        print("7 - Bağlantıyı kes")
        print("A - Ana Menüye Dön")

        alt_secim = input("Kullanmak istediğiniz menüyü seçiniz: ").strip().upper()

        if alt_secim == "1":
           personel.Personel_veriEkle()
        elif alt_secim=="2":
            personel.Tümverileri_Sil()  
        elif alt_secim=="3":
            personel.personel_BilgileriniGüncelle()
        elif alt_secim=="4":
            personel.personel_Sil()           
        elif alt_secim == "5":
            personel.tümVerileriGetir()
        elif alt_secim=="6":
            personel.istenilenVerileriGetir()
        elif alt_secim=="7":
            personel.bağlantıyıKes()         
          
        elif alt_secim == "A":
            print("Ana menüye dönülüyor...\n")
            break
        else:
            print("Geçersiz seçim. Tekrar deneyin.")  

def siparis_menu():
    siparisler=arayüz.Siparisler_Tablom()
    while True:
        print("\nSipariş İşlemleri Menüsü")
        print("1 - Veri Ekle")
        print("2 - Tüm Verileri Sil")
        print("3 - Ürün Bilgilerini Güncelleme")
        print("4 - İstenilen Veriyi Silme")
        print("5 - Tüm verileri getir")
        print("6 - İstenilen verileri getir")
        print("7 - Bağlantıyı kes")
        print("A - Ana Menüye Dön")

        alt_secim = input("Kullanmak istediğiniz menüyü seçiniz: ").strip().upper()

        if alt_secim == "1":
           siparisler.Siparis_veriEkle()
        elif alt_secim=="2":
            siparisler.Tümverileri_Sil()  
        elif alt_secim=="3":
            siparisler.siparis_BilgileriniGuncelle()
        elif alt_secim=="4":
            siparisler.Siparis_Sil()           
        elif alt_secim == "5":
           siparisler.tümVerileriGetir()
        elif alt_secim=="6":
            siparisler.siparis_VerileriniGetir()
        elif alt_secim=="7":
           siparisler.bağlantıyıKes()         
        elif alt_secim == "A":
            print("Ana menüye dö0nülüyor...\n")
            break
        else:
            print("Geçersiz seçim. Tekrar deneyin.")    
            0
if __name__ == "__main__":
    ana_menu()   