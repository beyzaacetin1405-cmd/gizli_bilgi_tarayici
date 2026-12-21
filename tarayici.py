import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

KURALLAR = [
    {"ad": "AWS Access Key ID", "regex": r"\bAKIA[0-9A-Z]{16}\b",
     "severity": "Critical",
     "oneri": "Anahtarı AWS IAM'den hemen devre dışı bırakıp yenisini üretin; .env kullanın."},
    {"ad": "AWS Secret Access Key",
     "regex": r"(?i)aws_secret_access_key\s*[=:]\s*['\"]?[A-Za-z0-9/+=]{40}",
     "severity": "Critical",
     "oneri": "Secret key'i iptal edin; kodda değil ortam değişkeninde tutun."},
    {"ad": "Google API Key", "regex": r"\bAIza[0-9A-Za-z_\-]{35}\b",
     "severity": "High",
     "oneri": "Google Cloud/AI Studio'dan anahtarı silin, yenisini kısıtlı yetkiyle oluşturun."},
    {"ad": "OpenAI API Key", "regex": r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{20,}\b",
     "severity": "Critical",
     "oneri": "Anahtarı OpenAI panelinden iptal edin; .env + .gitignore kullanın."},
    {"ad": "Özel Anahtar (Private Key)",
     "regex": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
     "severity": "Critical",
     "oneri": "Anahtar çiftini yenileyin ve eskisini her yerden kaldırın."},
    {"ad": "Koda Gömülü Parola/Token",
     "regex": r"(?i)(?:password|passwd|pwd|secret|token)\w*\s*[=:]\s*['\"][^'\"\s]{6,}['\"]",
     "severity": "Medium",
     "oneri": "Parolayı koddan çıkarıp ortam değişkeninden okuyun."},
]
DERLENMIS = [(k, re.compile(k["regex"])) for k in KURALLAR]
ATLANAN_KLASORLER = {".git", "venv", "outputs", "__pycache__", "docs", "node_modules"}

def maskele(deger):
    """Raporda gizli değeri açık yazmamak için ilk 4 karakter dışında maskeler."""
    return deger[:4] + "*" * max(len(deger) - 4, 0)


def tara_dosya(yol):
    """Tek bir dosyayı satır satır tarar, bulguların listesini döndürür."""
    bulgular = []
    try:
        satirlar = yol.read_text(encoding="utf-8").splitlines()
    except (UnicodeDecodeError, OSError):
        return bulgular
    for no, satir in enumerate(satirlar, start=1):
        for kural, desen in DERLENMIS:
            m = desen.search(satir)
            if m:
                bulgular.append({
                    "dosya": str(yol), "satir": no, "kural": kural["ad"],
                    "severity": kural["severity"],
                    "ornek": maskele(m.group(0)), "oneri": kural["oneri"],
                })
                break
    return bulgular

def tara_klasor(klasor):
    """Klasörü gezip her dosyayı tarar."""
    tum = []
    for yol in sorted(klasor.rglob("*")):
        if yol.is_file() and not (set(yol.parts) & ATLANAN_KLASORLER):
            tum.extend(tara_dosya(yol))
    return tum


def gitignore_kontrol(klasor):
    """.env var ama .gitignore'da yoksa uyarı üretir."""
    bulgular = []
    gi = klasor / ".gitignore"
    icerik = gi.read_text(encoding="utf-8") if gi.exists() else ""
    if (klasor / ".env").exists() and ".env" not in icerik.splitlines():
        bulgular.append({
            "dosya": str(klasor / ".env"), "satir": 0,
            "kural": ".env dosyası .gitignore'da değil", "severity": "High",
            "ornek": "-", "oneri": ".gitignore'a '.env' satırını ekleyin."})
    return bulgular

def rapor_yaz(bulgular, cikti):
    """Bulguları JSON, CSV, MD ve PNG olarak kaydeder."""
    cikti.mkdir(parents=True, exist_ok=True)
    sayac = Counter(b["severity"] for b in bulgular)
    sira = ["Critical", "High", "Medium", "Low"]

    (cikti / "rapor.json").write_text(json.dumps({
        "tarih": datetime.now().isoformat(timespec="seconds"),
        "toplam_bulgu": len(bulgular),
        "severity_ozeti": {s: sayac.get(s, 0) for s in sira},
        "bulgular": bulgular}, ensure_ascii=False, indent=2), encoding="utf-8")

    with open(cikti / "rapor.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["dosya", "satir", "kural", "severity", "ornek", "oneri"])
        w.writeheader()
        w.writerows(bulgular)

    md = ["# Tarama Özeti", "", f"Toplam bulgu: **{len(bulgular)}**", "",
          "| Severity | Adet |", "|---|---|"]
    md += [f"| {s} | {sayac.get(s, 0)} |" for s in sira]
    (cikti / "ozet.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    renk = {"Critical": "#b71c1c", "High": "#e65100", "Medium": "#f9a825", "Low": "#2e7d32"}
    plt.figure(figsize=(6, 4))
    plt.bar(sira, [sayac.get(s, 0) for s in sira], color=[renk[s] for s in sira])
    plt.title("Severity'ye göre bulgu sayısı")
    plt.ylabel("Bulgu sayısı")
    plt.tight_layout()
    plt.savefig(cikti / "severity_grafik.png", dpi=150)
    plt.close()
    return sayac

def main():
    ap = argparse.ArgumentParser(description="Gizli bilgi sızıntı tarayıcısı")
    ap.add_argument("klasor", nargs="?", default="ornek_dosyalar")
    ap.add_argument("--cikti", default="outputs")
    a = ap.parse_args()
    klasor = Path(a.klasor)
    bulgular = tara_klasor(klasor) + gitignore_kontrol(klasor)
    sayac = rapor_yaz(bulgular, Path(a.cikti))
    print(f"{len(bulgular)} bulgu -> {a.cikti}/ klasörüne yazıldı: {dict(sayac)}")


if __name__ == "__main__":
    main()

    