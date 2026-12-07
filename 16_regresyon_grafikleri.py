
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Tahmin sonuclarini oku
dosyalar = [
    ("Guney Kore", "outputs/tahmin_detay_kore.csv",
     "08_regresyon_kore.png"),
    ("Almanya LG30", "outputs/tahmin_detay_almanya.csv",
     "09_regresyon_almanya.png")
]

Path("outputs/grafikler").mkdir(
    parents=True, exist_ok=True
)

# 2. Iki isletme icin grafik olustur
for isletme, dosya, grafik_adi in dosyalar:

    veri = pd.read_csv(dosya)

    gercek = veri["gercek_kWh"]
    tahmin = veri["linear_kWh"]

    # 3. Sacilim grafigi
    plt.figure(figsize=(8, 6))

    plt.scatter(
        gercek, tahmin,
        alpha=0.2,
        s=10,
        label="Regresyon tahminleri"
    )

    # 4. Kusursuz tahmin cizgisi
    alt = min(gercek.min(), tahmin.min())
    ust = max(gercek.max(), tahmin.max())

    plt.plot(
        [alt, ust], [alt, ust],
        "--", color="red",
        label="Ideal tahmin (y=x)"
    )

    # 5. Basliklar
    plt.xlabel("Gercek tuketim (kWh)")
    plt.ylabel("Tahmin edilen tuketim (kWh)")
    plt.title(isletme + " - Dogrusal Regresyon")

    plt.legend()
    plt.grid(alpha=0.2)
    plt.tight_layout()

    # 6. Grafigi kaydet
    plt.savefig(
        "outputs/grafikler/" + grafik_adi,
        dpi=300
    )

    plt.show()
