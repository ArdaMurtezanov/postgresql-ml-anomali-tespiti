import pandas as pd
import numpy as np
from sqlalchemy import create_engine

DB_URL = "postgresql+psycopg2://postgres:SIFRENIZI_YAZIN@localhost:5432/anomali_db"
engine = create_engine(DB_URL)

hesaplar_df = pd.DataFrame({
    'musteri_adi': [f'Musteri_{i}' for i in range(1, 51)],
    'hesap_turu': np.random.choice(['Bireysel', 'Kurumsal', 'VIP'], size=50)
})
hesaplar_df.to_sql('hesaplar', engine, if_exists='append', index=False)
print("50 adet hesap kaydı oluşturuldu.")

df = pd.read_csv('creditcard.csv', nrows=20000)

islem_df = pd.DataFrame({
    'hesap_id': np.random.randint(1, 51, size=len(df)),
    'islem_tutari': df['Amount'],
    'ozellik_v1': df['V1'],
    'ozellik_v2': df['V2'],
    'ozellik_v3': df['V3'],
    'islem_zamani': pd.to_datetime('2025-01-01') + pd.to_timedelta(df['Time'], unit='s'),
    'gercek_etiket': df['Class']
})

islem_df.to_sql('islem_loglari', engine, if_exists='append', index=False)
print(f"{len(islem_df)} adet işlem logu PostgreSQL'e aktarıldı!")