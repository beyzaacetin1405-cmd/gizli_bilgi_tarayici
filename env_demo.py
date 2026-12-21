import os
from dotenv import load_dotenv

load_dotenv()
anahtar = os.getenv("GEMINI_API_KEY")

if not anahtar:
    print("GEMINI_API_KEY bulunamadı. .env.example'ı .env olarak kopyalayıp doldurun.")
else:
    print("Anahtar yüklendi (değeri asla yazdırılmaz). Uzunluk:", len(anahtar))