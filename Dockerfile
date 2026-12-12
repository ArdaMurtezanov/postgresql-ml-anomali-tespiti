FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Önce veriyi yükleyip sonra modeli eğitecek komut
CMD ["sh", "-c", "python veri_yukle.py && python model_egit.py"]