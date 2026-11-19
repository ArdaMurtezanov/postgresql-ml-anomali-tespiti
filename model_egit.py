import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 1. PostgreSQL Bağlantısı
DB_URL = "postgresql+psycopg2://postgres:SIFRENIZI_YAZIN@localhost:5432/anomali_db"
engine = create_engine(DB_URL)

# 2. Verinin SQL JOIN Sorgusu ile Veritabanından Çekilmesi
query = """
SELECT 
    i.islem_id,
    h.hesap_turu,
    i.islem_tutari,
    i.ozellik_v1,
    i.ozellik_v2,
    i.ozellik_v3,
    i.gercek_etiket
FROM islem_loglari i
JOIN hesaplar h ON i.hesap_id = h.hesap_id
WHERE i.islem_zamani >= '2025-01-01';
"""
df = pd.read_sql(query, engine)
print(f"Veritabanından çekilen toplam kayıt: {len(df)}")

# 3. Veri Ön İşleme
df = df.dropna()
df = pd.get_dummies(df, columns=['hesap_turu'], drop_first=True)

X = df.drop(columns=['islem_id', 'gercek_etiket'])
y = df['gercek_etiket']

X_train, X_test, y_train, y_test, id_train, id_test = train_test_split(
    X, y, df['islem_id'], test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 4. Random Forest Modelinin Eğitilmesi
model = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42)
model.fit(X_train_scaled, y_train)

# 5. Tahmin ve Performans Metrikleri (Raporunda bu çıktıları kullanacaksın)
y_pred = model.predict(X_test_scaled)
y_prob = model.predict_proba(X_test_scaled)[:, 1]

print("\n--- Model Performans Metrikleri ---")
print(f"Accuracy  : {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision : {precision_score(y_test, y_pred):.4f}")
print(f"Recall    : {recall_score(y_test, y_pred):.4f}")
print(f"F1-Score  : {f1_score(y_test, y_pred):.4f}")

# 6. Anomali Tespitlerinin Tekrar PostgreSQL'e Kaydedilmesi
sonuclar_df = pd.DataFrame({
    'islem_id': id_test.values,
    'tahmin_edilen_etiket': y_pred,
    'anomali_skoru': y_prob
})

anomali_olanlar = sonuclar_df[sonuclar_df['tahmin_edilen_etiket'] == 1]
anomali_olanlar.to_sql('anomali_kayitlari', engine, if_exists='append', index=False)
print(f"\nToplam {len(anomali_olanlar)} adet anomali tespiti PostgreSQL'e kaydedildi!")