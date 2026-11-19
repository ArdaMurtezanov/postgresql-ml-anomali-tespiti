# PostgreSQL ve Python ile Finansal Anomali Tespit Sistemi

Bu proje, ilişkisel veritabanı yönetim sistemi (PostgreSQL) ile Python tabanlı makine öğrenmesi (Random Forest) modelinin iki yönlü entegrasyonunu sağlayan uçtan uca bir finansal dolandırıcılık (anomali) tespit sistemidir.

## Mimari ve Özellikler
- **İlişkisel Veritabanı Tasarımı:** `hesaplar`, `islem_loglari` ve `anomali_kayitlari` tabloları (3NF).
- **Performans İndekslemesi:** `islem_zamani` ve `hesap_id` sütunlarında B-Tree indeksler (`1.641 ms` sorgu süresi).
- **Makine Öğrenmesi:** `class_weight='balanced'` ile eğitilmiş Random Forest modeli (**%99.75 Accuracy**, **0.7059 F1-Score**).
- **İki Yönlü Entegrasyon:** Verinin SQL `JOIN` ile çekilmesi ve anomali tahminlerinin olasılık skorlarıyla veritabanına geri yazılması.

## Kurulum ve Çalıştırma
1. PostgreSQL üzerinde `anomali_db` veritabanını oluşturun ve `schema.sql` dosyasını çalıştırın.
2. Kaggle [Credit Card Fraud Detection](https://kaggle.com) veri setinden `creditcard.csv` dosyasını ana dizine ekleyin.
3. Gerekli kütüphaneleri kurun:
   ```bash
   pip install pandas numpy scikit-learn sqlalchemy psycopg2-binary
   ```
4. `veri_yukle.py` ve `model_egit.py` dosyalarındaki `DB_URL` satırına kendi PostgreSQL şifrenizi girin.
5. Sırasıyla veriyi yükleyin ve modeli çalıştırın:
   ```bash
   python veri_yukle.py
   python model_egit.py
   ```