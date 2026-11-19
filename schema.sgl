CREATE TABLE hesaplar (
    hesap_id SERIAL PRIMARY KEY,
    musteri_adi VARCHAR(100) NOT NULL,
    hesap_turu VARCHAR(30) DEFAULT 'Bireysel',
    olusturma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE islem_loglari (
    islem_id SERIAL PRIMARY KEY,
    hesap_id INT REFERENCES hesaplar(hesap_id) ON DELETE CASCADE,
    islem_tutari NUMERIC(12, 2) NOT NULL,
    ozellik_v1 FLOAT,
    ozellik_v2 FLOAT,
    ozellik_v3 FLOAT,
    islem_zamani TIMESTAMP NOT NULL,
    gercek_etiket INT
);

CREATE INDEX idx_islem_zamani ON islem_loglari(islem_zamani);
CREATE INDEX idx_hesap_id ON islem_loglari(hesap_id);

CREATE TABLE anomali_kayitlari (
    kayit_id SERIAL PRIMARY KEY,
    islem_id INT REFERENCES islem_loglari(islem_id) ON DELETE CASCADE,
    tahmin_edilen_etiket INT NOT NULL,
    anomali_skoru FLOAT NOT NULL,
    tespit_zamani TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);