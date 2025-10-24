import mysql.connector

class VT_olustur():

    def __init__(self):
        self.mydb = mysql.connector.connect(
            host="localhost",
            user="root",  
            password="nur123"  #burayı değiştirmeyi unutmayın 
             
        )
        self.imlec = self.mydb.cursor()                                                 

        vt_adi = "Ecenur_Uzun" 

        
        self.cursor = self.mydb.cursor()

        print("\n\n---KURULUM İŞLEMLERİ BAŞLATILDI---\n")
        self.imlec.execute(f"CREATE DATABASE IF NOT EXISTS {vt_adi};")
        self.imlec.execute(f"USE {vt_adi}")
        self.mydb.commit()

    def tablolariOlustur(self):
        try:
            self.cursor.execute("""CREATE TABLE IF NOT EXISTS urunler 
                                (urun_id INT PRIMARY KEY AUTO_INCREMENT,
                                 urun VARCHAR(30),
                                 marka VARCHAR(25),
                                 urun_ismi VARCHAR(40),
                                 fiyat INT)""")

            self.cursor.execute("""CREATE TABLE IF NOT EXISTS musteriler 
                                (musteri_id INT PRIMARY KEY AUTO_INCREMENT,
                                 isim VARCHAR(20),
                                 soyisim VARCHAR(20),
                                 mail VARCHAR(255),
                                 telefon VARCHAR(15),
                                 adres VARCHAR(255))""")

            self.cursor.execute("""CREATE TABLE IF NOT EXISTS personel 
                                (personel_id INT PRIMARY KEY AUTO_INCREMENT,
                                 isim VARCHAR(20),
                                 soyisim VARCHAR(20),
                                 mail VARCHAR(255),
                                 telefon VARCHAR(15),
                                 maas INT)""")

            self.cursor.execute("""CREATE TABLE IF NOT EXISTS siparisler 
                                (siparis_id INT PRIMARY KEY AUTO_INCREMENT,
                                 musteri_id INT, 
                                 urun_id INT,
                                 satan_kisi_id INT,
                                 toplam_tutar INT,
                                 siparis_durumu VARCHAR(255),
                                 FOREIGN KEY (musteri_id) REFERENCES musteriler(musteri_id) ON DELETE CASCADE,
                                 FOREIGN KEY (urun_id) REFERENCES urunler(urun_id) ON DELETE CASCADE,
                                 FOREIGN KEY (satan_kisi_id) REFERENCES personel(personel_id) ON DELETE CASCADE)""")

            self.mydb.commit()
            print("Tablolar başarıyla oluşturuldu!")
        except mysql.connector.Error as err:
            print(f"Tablo oluşturma hatası: {err}")

    
    def verileriGir(self):
        try:
            self.cursor.execute("""INSERT INTO urunler (urun, marka, urun_ismi, fiyat) VALUES
                                ('Telefon', 'Xiaomi', 'Note 9 Pro', 10000),
                                ('Saat', 'Xiaomi', 'Mi Watch', 2500),
                                ('Telefon', 'Apple', 'iPhone 15 Pro', 99000),
                                ('Bilgisayar', 'Lenovo', 'Matepad', 40000),
                                ('Telefon', 'Samsung', 'Galaxy S23 Ultra', 45000),
                                ('Bilgisayar', 'Apple', 'MacBook Air M2', 55000),
                                ('Saat', 'Samsung', 'Galaxy Watch 6', 3000),
                                ('Tablet', 'Huawei', 'MatePad Pro', 27000),
                                ('Telefon', 'Oppo', 'Find X5', 32000),
                                ('Kulaklık', 'Sony', 'WH-1000XM5', 8000)""")
            self.mydb.commit()
            print("Ürün verileri başarıyla girildi!")
        except mysql.connector.Error as err:
            print(f"Veri ekleme hatası: {err}")

        try:
            self.cursor.execute("""INSERT INTO musteriler (isim, soyisim, mail, telefon, adres) VALUES
                                ('Ecenur', 'Uzun', 'ecenur@gmail.com', 05493875940, 'İstanbul'),
                                ('Merve', 'Erdoğan', 'merve@gmail.com', 05456789012, 'Ankara'),
                                ('Tarık', 'Pak', 'tarik@gmail.com', 05346789014, 'İzmir'),
                                ('Ali', 'Yılmaz', 'ali@gmail.com', 05412345678, 'Bursa'),
                                ('Ayşe', 'Kara', 'ayse@gmail.com', 05498765432, 'Antalya'),
                                ('Mustafa', 'Demir', 'mustafa@gmail.com', 05345678901, 'Adana'),
                                ('Zeynep', 'Çelik', 'zeynep@gmail.com', 05331234567, 'Eskişehir'),
                                ('Burak', 'Şahin', 'burak@gmail.com', 05454567890, 'Trabzon'),
                                ('Fatma', 'Aydın', 'fatma@gmail.com', 05467894532, 'Kayseri'),
                                ('Emre', 'Kaya', 'emre@gmail.com', 05321234598, 'Konya')""")

            self.mydb.commit()
            print("Müşteri verileri başarıyla girildi!")
        except mysql.connector.Error as err:
            print(f"Veri ekleme hatası: {err}")

        try:
            self.cursor.execute("""INSERT INTO personel (isim, soyisim, mail, telefon, maas) VALUES
                                ('Ece', 'Uzun', 'ece@firma.com', 05493875940, 25000),
                                ('Umay', 'Kara', 'umay@firma.com', 05456789123, 22000),
                                ('Adem', 'Tönge', 'adem@firma.com', 05346789234, 27000),
                                ('Can', 'Demir', 'can@firma.com', 05412345678, 24000),
                                ('Berk', 'Çelik', 'berk@firma.com', 05498765432, 26000),
                                ('Leyla', 'Aydın', 'leyla@firma.com', 05345678901, 28000),
                                ('Seda', 'Kara', 'seda@firma.com', 05331234567, 23000),
                                ('Serkan', 'Yılmaz', 'serkan@firma.com', 05454567890, 30000),
                                ('Melis', 'Şahin', 'melis@firma.com', 05467894532, 25000),
                                ('Mustafa', 'Güzel', 'mustafa@firma.com', 05321234598, 21000)""")

            self.mydb.commit()
            print("Personel verileri başarıyla girildi!")
        except mysql.connector.Error as err:
            print(f"Veri ekleme hatası: {err}")

        try:
            self.cursor.execute("""INSERT INTO siparisler (musteri_id, urun_id, satan_kisi_id, toplam_tutar, siparis_durumu) VALUES
                                (1, 1, 1, 10000, 'Hazırlanıyor'),
                                (2, 2, 2, 2500, 'Tamamlandı'),
                                (3, 3, 3, 99000, 'Kargoda'),
                                (4, 4, 4, 40000, 'Hazırlanıyor'),
                                (5, 5, 5, 80000, 'Tamamlandı'),
                                (6, 6, 6, 12000, 'Kargoda'),
                                (7, 7, 7, 20000, 'Hazırlanıyor'),
                                (8, 8, 8, 45000, 'Tamamlandı'),
                                (9, 9, 9, 19000, 'Kargoda'),
                                (10, 10, 10, 60000, 'Hazırlanıyor')""")

            self.mydb.commit()
            print("Sipariş verileri başarıyla girildi!")

            
            self.cursor.execute("SELECT * FROM urunler")
            self.cursor.fetchall()

            
            self.cursor.execute("SELECT * FROM musteriler")
            self.cursor.fetchall()

            self.cursor.execute("SELECT * FROM personel")
            self.cursor.fetchall()

            
            self.cursor.execute("SELECT * FROM siparisler")
            self.cursor.fetchall()


        except mysql.connector.Error as err:
            print(f"Veri ekleme hatası: {err}")

            

    def baglantiyiKapat(self):
        self.mydb.close()
        print("Bağlantı kapatıldı.")



class Urunler_Tablom():

    def __init__(self):
        
        self.mydb = mysql.connector.connect(
            host="localhost",
            user="root",  
            password="nur123",
            database="ecenur_uzun"
            
            
        )
        self.cursor = self.mydb.cursor()  

    def veriEkle(self):
        print("Eklemek istediğiniz ürün bilgilerini sırasıyla tek tek yazınız...")
        urun_id = input("Ürünün id sini girin :")
        urun = input("Ürün Tipi (Örnek: Tablet, Telefon, Bilgisayar): ")
        marka = input("Marka (Örnek: Huawei, Samsung, Monster): ")
        urun_ismi = input("Ürün İsmi (Örnek: Mate Pad 9, S24 Ultra): ")
        fiyat = input("Fiyat (Örnek: 15000): ")

        query = "INSERT INTO urunler (urun_id, urun, marka, urun_ismi, fiyat) VALUES (%s, %s, %s, %s, %s)"
        values=(urun_id, urun, marka, urun_ismi, fiyat)

        try:
            self.cursor.execute(query,values)
            self.mydb.commit()  
            print("Ürün başarıyla eklendi.")
        except Exception as e:
            print("Veri ekleme sırasında bir hata oluştu:", e)

    def Tümverileri_Sil(self):
        try:
           
            self.cursor.execute("DELETE FROM urunler")
            self.mydb.commit()  
            print("Ürünler tablosundaki tüm veriler silindi!")
        except mysql.connector.Error as err:
            print(f"Veri silme hatası: {err}")

    def urunler_BilgileriniGüncelle(self):
        eskifiyat = input("Eski fiyatı girin: ")
        fiyat = input("Yeni fiyatı girin: ")
        marka = input("Yeni marka ismini girin: ")
        urun_ismi = input("Yeni ürün ismini girin: ")
        urun = input("Yeni ürün tipini girin: ")
        query = '''UPDATE urunler SET fiyat = %s, marka = %s, urun_ismi = %s, urun = %s WHERE fiyat = %s'''
        values = (fiyat, marka, urun_ismi, urun, eskifiyat)
        try:
            self.cursor.execute(query, values)
            self.mydb.commit()  
            print("Veri başarıyla güncellendi.")
        except mysql.connector.Error as err:
            print(f"Veri güncelleme hatası: {err}")

    def istenilen_veriyi_Sil(self):
        print("Hangi veriyi silmek istediğinizi seçin :")
        print("Ürün İD için '1'e basınız")
        print("Ürün için '2' basınız")
        print("Marka için '3'e basınız")
        print("Ürün ismi için '4'e basınız")
        secim = input()
        
        if secim == "1":
            query = "DELETE FROM urunler WHERE urun_id = %s"
            silinecek = int(input("Silmek istediğiniz İD numarasını giriniz :"))
            values = (silinecek,)
            self.cursor.execute(query, values)
            self.mydb.commit()  
            print(f"Ürün ID {silinecek} başarıyla silindi.")
        elif secim == "2":
            urun = input("Silmek istediğiniz ürünü giriniz :")
            query = "DELETE FROM urunler WHERE urun = %s"
            values = (urun,)
            self.cursor.execute(query, values)
            self.mydb.commit()  
            print(f"'{urun}' ürünü başarıyla silindi.")
        elif secim == "3":
            marka = input("Silmek istediğiniz markayı giriniz :")
            query = "DELETE FROM urunler WHERE marka = %s"
            values = (marka,)
            self.cursor.execute(query, values)
            self.mydb.commit()  
            print(f"'{marka}' markası başarıyla silindi.")
        elif secim == "4":
            urun_ismi = input("Silmek istediğiniz ürünü ismini giriniz :")
            query = "DELETE FROM urunler WHERE urun_ismi = %s"
            values = (urun_ismi,)
            self.cursor.execute(query, values)
            self.mydb.commit()  
            print(f"'{urun_ismi}' ürünü başarıyla silindi.")
        else:
            print("Yanlış tuşlama, lütfen tekrar deneyin.")

    def tümVerileriGetir(self):
        query = "SELECT * FROM urunler"
        self.cursor.execute(query)
        results = self.cursor.fetchall()  
        print("---------------\n Ürünler Listesi\n---------------")
        for row in results:
            print(row)


    def istenilenUrunVerileriniGetir(self):
        print("Hangi ürüne göre veriyi getirmek istediğinizi seçin:")
        print("Ürün İD için '1'e basınız")
        print("Ürün Kategori (urun) için '2'ye basınız")
        print("Marka için '3'e basınız")
        print("Ürün İsmi için '4'e basınız")
        print("Fiyat için '5'e basınız")
        secim = input()
        secim = int(secim)

        if secim == 1:
            urun_id = int(input("Getirmek istediğiniz Ürün İD'sini giriniz: "))
            query = "SELECT * FROM urunler WHERE urun_id = %s"
            self.cursor.execute(query, (urun_id,))
            sonuc = self.cursor.fetchall()

        elif secim == 2:
            urun_kategori = input("Getirmek istediğiniz ürün kategorisini (urun) giriniz: ")
            query = "SELECT * FROM urunler WHERE urun = %s"
            self.cursor.execute(query, (urun_kategori,))
            sonuc = self.cursor.fetchall()

        elif secim == 3:
            marka = input("Getirmek istediğiniz markayı giriniz: ")
            query = "SELECT * FROM urunler WHERE marka = %s"
            self.cursor.execute(query, (marka,))
            sonuc = self.cursor.fetchall()

        elif secim == 4:
            urun_ismi = input("Getirmek istediğiniz ürün ismini giriniz: ")
            query = "SELECT * FROM urunler WHERE urun_ismi = %s"
            self.cursor.execute(query, (urun_ismi,))
            sonuc = self.cursor.fetchall()

        elif secim == 5:
            fiyat = int(input("Getirmek istediğiniz fiyat değerini giriniz: "))
            query = "SELECT * FROM urunler WHERE fiyat = %s"
            self.cursor.execute(query, (fiyat,))
            sonuc = self.cursor.fetchall()

        else:
            print("Yanlış bir tuşlama yaptınız, lütfen tekrar deneyin :)")
            return

        if sonuc:
            for row in sonuc:
                print(row)
            print("İstenen veriler başarıyla getirildi.")
        else:
            print("Hiçbir kayıt bulunamadı.")



    def bağlantıyıKes(self):
        self.mydb.close()  
        print("Bağlantı kapatıldı.\n---KURULUM İŞLEMİ TAMAMLANDI---")     

class Musteriler_Tablom(): 
                               
    def __init__(self):
         self.mydb = mysql.connector.connect(
            host="localhost",
            user="root",  
            password="nur123",
            database="ecenur_uzun"
        )
         self.cursor = self.mydb.cursor()


    def musteri_veriEkle(self):
        print("Eklemek istediğiniz veri kalıplarını sırasıyla tek tek yazınız...")
        musteri_id = input("Müşteri ID: ")
        isim = input("İsim: ")
        soyisim = input("Soyisim: ")
        mail = input("Mail: ")
        telefon = input("Telefon: ")
        adres = input("Adres: ")
        query = "INSERT INTO musteriler (musteri_id, isim, soyisim, mail, telefon, adres) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (musteri_id, isim, soyisim, mail, telefon, adres)
        self.cursor.execute(query,values)

        try:
            self.cursor.execute(query,values)
            self.mydb.commit()  
            print("Müşteria başarıyla eklendi.")
        except Exception as e:
            print("Veri ekleme sırasında bir hata oluştu:", e)

    def Tümverileri_Sil(self):
        self.cursor.execute("DELETE FROM musteriler")

    def tümverilerigetir(self):
        query="select * from musteriler"

        self.cursor.execute(query)

    def Musteriler_BilgileriniGüncelle(self, eskiİsim, isim, soyisim, mail, telefon,adres):
        eski_isim = input("Güncellenecek personelin mevcut ismi: ")
        yeni_isim = input("Yeni isim: ")
        soyisim = input("Yeni soyisim: ")
        mail = input("Yeni mail: ")
        telefon = input("Yeni telefon: ")
        adres = input("Yeni Adres: ")

        query = "UPDATE musteriler SET isim = %s, soyisim = %s, mail = %s, telefon = %s, maas = %s WHERE isim = %s"
        values = (yeni_isim, soyisim, mail, telefon, adres, eski_isim)
        self.cursor.execute(query,values)

    def musteriler_Sil(self): 
        print("Hangi veriyi silmek istediğinizi seçin :")
        print("Müşteri İD için '1'e basınız")
        print("isim için '2' basınız")
        print("soyisim için '3'e basınız")
        print("mail için '4'e basınız")
        print("telefon için '5'e basınız")
        print("adres için '6'e basınız")

        secim = input().strip()

        kolonlar = {
            "1": "musteri_id",
            "2": "isim",
            "3": "soyisim",
            "4": "mail",
            "5": "telefon",
            "6": "adres"
        }

        if secim not in kolonlar:
            print("Tekrar deneyiniz, yanlış tuşlama yaptınız :)")
            return

        kolon = kolonlar[secim]
        silinecek = input(f"Silmek istediğiniz {kolon} değerini giriniz: ").strip()

        
        if secim == "1":
            try:
                silinecek = int(silinecek)
            except ValueError:
                print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                return

        
        kontrol_query = f"SELECT COUNT(*) FROM musteriler WHERE {kolon} = %s"
        self.cursor.execute(kontrol_query, (silinecek,))  
        sonuc = self.cursor.fetchone()

        if sonuc[0] > 0:
            delete_query = f"DELETE FROM musteriler WHERE {kolon} = %s"
            self.cursor.execute(delete_query, (silinecek,))  
            self.mydb.commit()
            print(f"'{silinecek}' başarıyla silindi.")
        else:
            print(f"'{silinecek}' bulunamadı.")

    def musteriler_Sil(self): 
            print("Hangi veriyi silmek istediğinizi seçin :")
            print("Müşteri İD için '1'e basınız")
            print("isim için '2' basınız")
            print("soyisim için '3'e basınız")
            print("mail için '4'e basınız")
            print("telefon için '5'e basınız")
            print("adres için '6'e basınız")

            secim = input().strip()

            if secim == "1":  
                silinecek = input("Silmek istediğiniz Müşteri ID numarasını giriniz: ").strip()
                try:
                    silinecek = int(silinecek)  
                except ValueError:
                    print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                    return

            elif secim == "2":  
                silinecek = input("Silmek istediğiniz ismi giriniz: ").strip()
                if len(silinecek) == 0:
                    print("Geçersiz bir isim girdiniz. Lütfen boş bırakmayın.")
                    return

            elif secim == "3":  
                silinecek = input("Silmek istediğiniz soyismi giriniz: ").strip()
                if len(silinecek) == 0:
                    print("Geçersiz bir soyisim girdiniz. Lütfen boş bırakmayın.")
                    return

            elif secim == "4":  
                silinecek = input("Silmek istediğiniz mail adresini giriniz: ").strip()
                if len(silinecek) == 0:
                    print("Geçersiz bir mail girdiniz. Lütfen boş bırakmayın.")
                    return

            elif secim == "5":  
                silinecek = input("Silmek istediğiniz telefon numarasını giriniz: ").strip()
                if not silinecek.isdigit():
                    print("Geçersiz bir telefon numarası girdiniz. Lütfen sadece rakam girin.")
                    return

            elif secim == "6":  
                silinecek = input("Silmek istediğiniz adresi giriniz: ").strip()
                if len(silinecek) == 0:
                    print("Geçersiz bir adres girdiniz. Lütfen boş bırakmayın.")
                    return

            else:
                print("Tekrar deneyiniz, yanlış tuşlama yaptınız :)")
                return

            
            kolonlar = {
                "1": "musteri_id",
                "2": "isim",
                "3": "soyisim",
                "4": "mail",
                "5": "telefon",
                "6": "adres"
            }

            kolon = kolonlar[secim]
            kontrol_query = f"SELECT COUNT(*) FROM musteriler WHERE {kolon} = %s"
            self.cursor.execute(kontrol_query, (silinecek,))  # Tuple formatı
            sonuc = self.cursor.fetchone()

            if sonuc[0] > 0:
                delete_query = f"DELETE FROM musteriler WHERE {kolon} = %s"
                self.cursor.execute(delete_query, (silinecek,))  # Tuple formatı
                self.mydb.commit()
                print(f"'{silinecek}' başarıyla silindi.")
            else:
                print(f"'{silinecek}' bulunamadı.")



    def tümVerileriGetir(self):
        query="select * from musteriler"

        print("---------------\n Müşteriler Listesi\n---------------")
        self.cursor.execute(query)
        results = self.cursor.fetchall()
        for a in results:
            print(a)
    def istenilenVerileriGetir(self):
        print("Hangi veriyi getirmek istediğinizi seçin :")
        print("Müşteri İD için '1'e basınız")
        print("isim için '2'ye basınız")
        print("soyisim için '3'e basınız")
        print("mail  için '4'e basınız")
        print("telefon için '5' e basın")
        print("adres için '6'ya basın" )
        secim = input()
        secim=int(secim)

        if secim == 1:
            musteri_id = int(input("Getirmek istediğiniz Müşteri İD'sini giriniz: "))
            query = "SELECT * FROM musteriler WHERE musteri_id = %s"
            self.cursor.execute(query, (musteri_id,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 2:
            isim = input("Getirmek istediğiniz ismi giriniz: ")
            query = "SELECT * FROM musteriler WHERE isim = %s"
            self.cursor.execute(query, (isim,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 3:
            soyisim = input("Getirmek istediğiniz Soy adını giriniz: ")
            query = "SELECT * FROM musteriler WHERE soyisim = %s"
            self.cursor.execute(query, (soyisim,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 4:
            mail = input("Getirmek istediğiniz mail adını giriniz: ")
            query = "SELECT * FROM musteriler WHERE mail = %s"
            self.cursor.execute(query, (mail,))
            sonuc = self.cursor.fetchall()
        elif secim == 5:
            telefon = input("Getirmek istediğiniz Ürün ismini giriniz: ")
            query = "SELECT * FROM musteriler WHERE telefon = %s"
            self.cursor.execute(query, (telefon,))
            sonuc = self.cursor.fetchall()  
        elif secim == 6:
            adres = input("Getirmek istediğiniz adresi giriniz: ")
            query = "SELECT * FROM musteriler WHERE adres = %s"
            self.cursor.execute(query, (adres,))
            sonuc = self.cursor.fetchall()
            
        else:
            print("Yanlış bir tuşlama yaptınız, lütfen tekrar deneyin :)")
            return

        if sonuc:
            for row in sonuc:
                print(row)
            print("İstenen veriler başarıyla getirildi:")
            
        else:
            print("Hiçbir kayıt bulunamadı.")
        
    def bağlantıyıKes(self):
        self.mydb.close()
        print("Bağlantı kapatıltı\n\n---KURULUM İŞLEMİ TAMAMLANDI---\n")

class Personel_Tablom(): 
                               
    def __init__(self):
         self.mydb = mysql.connector.connect(
            host="localhost",
           user="root",  
            password="nur123",
            database="ecenur_uzun"
        )
         self.cursor = self.mydb.cursor()

    def Personel_veriEkle(self):
        print("Eklemek istediğiniz veri kalıplarını sırasıyla tek tek yazınız...")
        personel_id = input("Personel ID: ")
        isim = input("İsim: ")
        soyisim = input("Soyisim: ")
        mail = input("Mail: ")
        telefon = input("Telefon: ")
        maas = input("Maaş: ")
        query = "INSERT INTO personel (personel_id, isim, soyisim, mail, telefon, maas) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (personel_id, isim, soyisim, mail, telefon, maas)
        self.cursor.execute(query,values)
        try:
            self.cursor.execute(query,values)
            self.mydb.commit()  
            print("Personel başarıyla eklendi.")
        except Exception as e:
            print("Veri ekleme sırasında bir hata oluştu:", e)

    def tümverilerigetir(self):
        query="select * from personel"

        self.cursor.execute(query)
    def Tümverileri_Sil(self):
        self.cursor.execute("DELETE FROM personel")

    def personel_BilgileriniGüncelle(self, eskiİsim, isim, soyisim, mail, telefon,maas):
        eski_isim = input("Güncellenecek personelin mevcut ismi: ")
        yeni_isim = input("Yeni isim: ")
        soyisim = input("Yeni soyisim: ")
        mail = input("Yeni mail: ")
        telefon = input("Yeni telefon: ")
        maas = input("Yeni maaş: ")

        query = "UPDATE musteriler SET isim = %s, soyisim = %s, mail = %s, telefon = %s, maas = %s WHERE isim = %s"
        values = (yeni_isim, soyisim, mail, telefon, maas, eski_isim)
        self.cursor.execute(query,values)
       


    def personel_Sil(self): 
        print("Hangi veriyi silmek istediğinizi seçin :")
        print("Personel İD için '1'e basınız")
        print("İsim için '2' basınız")
        print("Soyisim için '3'e basınız")
        print("Mail için '4'e basınız")
        print("Telefon için '5'e basınız")
        print("Maaş için '6'e basınız")
        
        secim = input().strip()

        if secim == "1":  
            silinecek = input("Silmek istediğiniz Personel İD numarasını giriniz: ").strip()
            try:
                silinecek = int(silinecek)  
            except ValueError:
                print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                return

            query = "DELETE FROM personel WHERE personel_id = %s"
            values = (silinecek,)
            self.cursor.execute(query, values)
            self.mydb.commit()
            print(f"Personel ID {silinecek} başarıyla silindi.")

        elif secim == "2":  
            isim = input("Silmek istediğiniz Personel İsmini giriniz: ").strip()
            if not isim:
                print("Geçersiz bir isim girdiniz. Lütfen boş bırakmayın.")
                return

            query = "DELETE FROM personel WHERE isim = %s"
            values = (isim,)
            self.cursor.execute(query, values)
            self.mydb.commit()
            print(f"'{isim}' isim başarıyla silindi.")

        elif secim == "3": 
            soyisim = input("Silmek istediğiniz Personel Soyismini giriniz: ").strip()
            if not soyisim:
                print("Geçersiz bir soyisim girdiniz. Lütfen boş bırakmayın.")
                return

            query = "DELETE FROM personel WHERE soyisim = %s"
            values = (soyisim,)
            self.cursor.execute(query, values)
            self.mydb.commit()
            print(f"'{soyisim}' soyisim başarıyla silindi.")

        elif secim == "4":  
            mail = input("Silmek istediğiniz Mail adresini giriniz: ").strip()
            if not mail:
                print("Geçersiz bir mail adresi girdiniz. Lütfen boş bırakmayın.")
                return

            query = "DELETE FROM personel WHERE mail = %s"
            values = (mail,)
            self.cursor.execute(query, values)
            self.mydb.commit()
            print(f"'{mail}' mail başarıyla silindi.")

        elif secim == "5":  
            telefon = input("Silmek istediğiniz Telefon numarasını giriniz: ").strip()
            if not telefon:
                print("Geçersiz bir telefon numarası girdiniz. Lütfen boş bırakmayın.")
                return

            query = "DELETE FROM personel WHERE telefon = %s"
            values = (telefon,)
            self.cursor.execute(query, values)
            self.mydb.commit()
            print(f"'{telefon}' telefon başarıyla silindi.")

        elif secim == "6":  
            maas = input("Silmek istediğiniz Maaşı giriniz: ").strip()
            try:
                maas = float(maas)  
            except ValueError:
                print("Geçersiz bir maaş girdiniz. Lütfen bir sayı girin.")
                return

            query = "DELETE FROM personel WHERE maas = %s"
            values = (maas,)
            self.cursor.execute(query, values)
            self.mydb.commit()
            print(f"Maaş '{maas}' başarıyla silindi.")

        else:
            print("Yanlış tuşlama, lütfen tekrar deneyin.")
            return

            
        print("Veri başarıyla silindiii :)")

    def tümVerileriGetir(self):
        query="select * from personel"

        print("---------------\n Personel Listesi\n---------------")
        self.cursor.execute(query)
        results = self.cursor.fetchall()
        for a in results:
            print(a)
    def istenilenVerileriGetir(self):
        print("Hangi veriyi getirmek istediğinizi seçin :")
        print("Personel İD için '1'e basınız")
        print("isim için '2'ye basınız")
        print("soyisim için '3'e basınız")
        print("mail  için '4'e basınız")
        print("telefon için '5' e basın")
        print("Maaş için '6'ya basın" )
        secim = input()
        secim=int(secim)
        
        if secim == 1:
            musteri_id = int(input("Getirmek istediğiniz Personel İD'sini giriniz: "))
            query = "SELECT * FROM personel WHERE personel_id = %s"
            self.cursor.execute(query, (musteri_id,))
            sonuc = self.cursor.fetchall()
            
        elif secim ==2:
            isim = input("Getirmek istediğiniz ismi giriniz: ")
            query = "SELECT * FROM personel WHERE isim = %s"
            self.cursor.execute(query, (isim,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 3:
            soyisim = input("Getirmek istediğiniz Soy adını giriniz: ")
            query = "SELECT * FROM personel WHERE soyisim = %s"
            self.cursor.execute(query, (soyisim,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 4:
            mail = input("Getirmek istediğiniz mail adını giriniz: ")
            query = "SELECT * FROM personel WHERE mail = %s"
            self.cursor.execute(query, (mail,))
            sonuc = self.cursor.fetchall()
        elif secim == 5:
            telefon = input("Getirmek istediğiniz telefonu giriniz: ")
            query = "SELECT * FROM personel WHERE telefon = %s"
            self.cursor.execute(query, (telefon,))
            sonuc = self.cursor.fetchall()  
        elif secim == 6:
            maas = input("Getirmek istediğiniz Maaş giriniz: ")
            query = "SELECT * FROM personel WHERE maas = %s"
            self.cursor.execute(query, (maas,))
            sonuc = self.cursor.fetchall()
            
        else:
            print("Yanlış bir tuşlama yaptınız, lütfen tekrar deneyin :)")
            return

        if sonuc:
            for row in sonuc:
                print(row)
            print("İstenen veriler başarıyla getirildi:")
            
        else:
            print("Hiçbir kayıt bulunamadı.")
        
    def bağlantıyıKes(self):
        self.mydb.close()
        print("Bağlantı kapatıltı\n\n---KURULUM İŞLEMİ TAMAMLANDI---\n")


class Siparisler_Tablom():
    def __init__(self):
         self.mydb = mysql.connector.connect(
            host="localhost",
           user="root",  
            password="nur123",
            database="ecenur_uzun"
        )
         self.cursor = self.mydb.cursor()
        

    
    def Siparis_veriEkle(self):

            print("Eklemek istediğiniz sipariş bilgilerini sırasıyla tek tek yazınız...")
            siparis_id = input("Sipariş ID (int): ")
            musteri_id = input("Müşteri ID (int): ")
            urun_id = input("Ürün ID (int): ")
            satan_kisi_id = input("Satan Kişi ID (int): ")
            toplam_tutar = input("Toplam Tutar (int): ")
            siparis_durumu = input("Sipariş Durumu (varchar): ")

            query = "INSERT INTO siparis (siparis_id, musteri_id, urun_id, satan_kisi_id, toplam_tutar, siparis_durumu) VALUES (%s, %s, %s, %s, %s, %s) "
            values = (siparis_id, musteri_id, urun_id, satan_kisi_id, toplam_tutar, siparis_durumu)
            self.cursor.execute(query, values)

            try:
                self.cursor.execute(query,values)
                self.mydb.commit()  
                print("Sipariş başarıyla eklendi.")
            except Exception as e:
                print("Veri ekleme sırasında bir hata oluştu:", e)

    def Tümverileri_Sil(self):
        self.cursor.execute("DELETE FROM urunler")

    def siparis_BilgileriniGuncelle(self, eski_siparis_id, siparis_id, musteri_id, urun_id, satan_kisi_id, toplam_tutar, siparis_durumu):
            eski_siparis_id = input("Güncellenecek siparişin mevcut ID'si: ")
            yeni_siparis_id = input("Yeni Sipariş ID: ")
            musteri_id = input("Yeni Müşteri ID: ")
            urun_id = input("Yeni Ürün ID: ")
            satan_kisi_id = input("Yeni Satan Kişi ID: ")
            toplam_tutar = input("Yeni Toplam Tutar: ")
            siparis_durumu = input("Yeni Sipariş Durumu: ")

            query = """
            UPDATE siparis 
            SET siparis_id = %s, musteri_id = %s, urun_id = %s, satan_kisi_id = %s, toplam_tutar = %s, siparis_durumu = %s 
            WHERE siparis_id = %s
            """
            values = (yeni_siparis_id, musteri_id, urun_id, satan_kisi_id, toplam_tutar, siparis_durumu, eski_siparis_id)
            self.cursor.execute(query, values)


    def Siparis_Sil(self):
        print("Hangi veriyi silmek istediğinizi seçin :")
        print("Sipariş ID için '1'e basınız")
        print("Müşteri ID için '2'ye basınız")
        print("Ürün ID için '3'e basınız")
        print("Satan Kişi ID için '4'e basınız")
        print("Toplam Tutar için '5'e basınız")
        print("Sipariş Durumu için '6'ya basınız")
        
        secim = input("Seçiminizi yapınız: ").strip()

        if secim == "1":
            silinecek = input("Silmek istediğiniz Sipariş ID'yi giriniz: ").strip()
            try:
                silinecek = int(silinecek)
            except ValueError:
                print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                return
            query = "DELETE FROM siparis WHERE siparis_id = %s"

        elif secim == "2":
            silinecek = input("Silmek istediğiniz Müşteri ID'yi giriniz: ").strip()
            try:
                silinecek = int(silinecek)
            except ValueError:
                print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                return
            query = "DELETE FROM siparis WHERE musteri_id = %s"

        elif secim == "3":
            silinecek = input("Silmek istediğiniz Ürün ID'yi giriniz: ").strip()
            try:
                silinecek = int(silinecek)
            except ValueError:
                print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                return
            query = "DELETE FROM siparis WHERE urun_id = %s"

        elif secim == "4":
            silinecek = input("Silmek istediğiniz Satan Kişi ID'yi giriniz: ").strip()
            try:
                silinecek = int(silinecek)
            except ValueError:
                print("Geçersiz bir ID girdiniz. Lütfen bir sayı girin.")
                return
            query = "DELETE FROM siparis WHERE satan_kisi_id = %s"

        elif secim == "5":
            silinecek = input("Silmek istediğiniz Toplam Tutar'ı giriniz: ").strip()
            try:
                silinecek = float(silinecek)
            except ValueError:
                print("Geçersiz bir tutar girdiniz. Lütfen bir sayı girin.")
                return
            query = "DELETE FROM siparis WHERE toplam_tutar = %s"

        elif secim == "6":
            print("Silmek istediğiniz sipariş durumu aşağıdakilerden biri olmalıdır:")
            print("1. Hazırlanıyor")
            print("2. Sipariş Hazır")
            print("3. Kargoya Verildi")

            silinecek_durum = input("Silmek istediğiniz sipariş durumunu giriniz: ").strip()
            gecerli_durumlar = ["Hazırlanıyor", "Sipariş Hazır", "Kargoya Verildi"]

            if silinecek_durum not in gecerli_durumlar:
                print("Geçersiz bir sipariş durumu girdiniz. Lütfen geçerli bir durum girin.")
                return
            query = "DELETE FROM siparis WHERE siparis_durumu = %s"
            silinecek = silinecek_durum

        else:
            print("Geçersiz bir seçim yaptınız. Lütfen tekrar deneyiniz.")
            return

        
        kontrol_query = f"SELECT COUNT(*) FROM siparis WHERE {query.split('WHERE ')[1]}"
        self.cursor.execute(kontrol_query, (silinecek,))
        sonuc = self.cursor.fetchone()

        if sonuc[0] > 0:
            self.cursor.execute(query, (silinecek,))
            self.mydb.commit()
            print(f"'{silinecek}' başarıyla silindi.")
        else:
            print(f"'{silinecek}' bulunamadı.")


    def tümVerileriGetir(self):
        query="select * from siparisler"
        print("---------------\n Siparişler Listesi\n---------------")
        self.cursor.execute(query)
        results = self.cursor.fetchall()
        for a in results:
            print(a)

    
    def siparis_VerileriniGetir(self):
        print("Hangi veriyi getirmek istediğinizi seçin :")
        print("Sipariş İD için '1'e basınız")
        print("Müşteri İD için '2'ye basınız")
        print("Ürün İD için '3'e basınız")
        print("Satan Kişi İD için '4'e basınız")
        print("Toplam Tutar için '5'e basınız")
        print("Sipariş Durumu için '6'ya basınız")
        
        secim = input("Seçiminizi yapınız: ")
        secim=int(secim)
        
        if secim == 1:
            siparis_id = int(input("Getirmek istediğiniz Sipariş İD'sini giriniz: "))
            query = "SELECT * FROM siparis WHERE siparis_id = %s"
            self.cursor.execute(query, (siparis_id,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 2:
            musteri_id = int(input("Getirmek istediğiniz Müşteri İD'sini giriniz: "))
            query = "SELECT * FROM siparis WHERE musteri_id = %s"
            self.cursor.execute(query, (musteri_id,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 3:
            urun_id = int(input("Getirmek istediğiniz Ürün İD'sini giriniz: "))
            query = "SELECT * FROM siparis WHERE urun_id = %s"
            self.cursor.execute(query, (urun_id,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 4:
            satan_kisi_id = int(input("Getirmek istediğiniz Satan Kişi İD'sini giriniz: "))
            query = "SELECT * FROM siparis WHERE satan_kisi_id = %s"
            self.cursor.execute(query, (satan_kisi_id,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 5:
            toplam_tutar = int(input("Getirmek istediğiniz Toplam Tutarı giriniz: "))
            query = "SELECT * FROM siparis WHERE toplam_tutar = %s"
            self.cursor.execute(query, (toplam_tutar,))
            sonuc = self.cursor.fetchall()
            
        elif secim == 6:
            siparis_durumu = input("Getirmek istediğiniz Sipariş Durumunu giriniz: ")
            query = "SELECT * FROM siparis WHERE siparis_durumu = %s"
            self.cursor.execute(query, (siparis_durumu,))
            sonuc = self.cursor.fetchall()
            
        else:
            print("Yanlış bir tuşlama yaptınız, lütfen tekrar deneyin :)")
            return

        if sonuc:                 
            for row in sonuc:
                print(row)
            print("İstenen veriler başarıyla getirildi:")
            
        else:
            print("Hiçbir kayıt bulunamadı.")


        
    def bağlantıyıKes(self):
        self.mydb.close()
        print("Bağlantı kapatıltı\n\n---KURULUM İŞLEMİ TAMAMLANDI---\n")
