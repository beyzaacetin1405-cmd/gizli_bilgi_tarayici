import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

adimlar = [
    "Klasör seç\n(ornek_dosyalar/)",
    "Dosyaları gez\n(.git, venv, outputs\natlanır)",
    "Her satırı regex\nkurallarıyla\nkarşılaştır",
    "Eşleşme varsa kaydet:\ndosya, satır, kural,\nseverity, öneri\n(değer maskelenir)",
    "Rapor yaz:\nrapor.json, rapor.csv\nozet.md, grafik.png",
]

fig, ax = plt.subplots(figsize=(14, 3))
ax.axis("off")
ax.set_xlim(0, 14)
ax.set_ylim(0, 3)

for i, metin in enumerate(adimlar):
    x = 0.3 + i * 2.8
    ax.add_patch(FancyBboxPatch((x, 0.7), 2.2, 1.6, boxstyle="round,pad=0.05",
                                fc="#e3f2fd", ec="#1565c0"))
    ax.text(x + 1.1, 1.5, metin, ha="center", va="center", fontsize=9)
    if i < len(adimlar) - 1:
        ax.annotate("", xy=(x + 2.75, 1.5), xytext=(x + 2.25, 1.5),
                    arrowprops=dict(arrowstyle="->"))

plt.savefig("docs/akis_semasi.png", dpi=150, bbox_inches="tight")
print("docs/akis_semasi.png oluşturuldu")