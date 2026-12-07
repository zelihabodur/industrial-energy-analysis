
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Temiz veri setlerimiz
dosyalar = [
    ("Guney Kore", "outputs/kore_temiz.csv",
     "10_korelasyon_kore.png"),
    ("Almanya LG30", "outputs/almanya_LG30_temiz.csv",
     "11_korelasyon_almanya.png")
]

Path("outputs/grafikler").mkdir(
    parents=True, exist_ok=True
)

# 2. Her isletme icin korelasyon hesapla
for isletme, dosya, grafik_adi in dosyalar:

    veri = pd.read_csv(dosya)
    enerji = veri["enerji_kWh"]

    tablo = pd.DataFrame({
        "simdiki": enerji,
        "onceki_1": enerji.shift(1),
        "onceki_96": enerji.shift(96)
    }).dropna()

    # 3. Pearson korelasyon katsayilari
    r_1 = tablo["simdiki"].corr(
        tablo["onceki_1"]
    )

    r_96 = tablo["simdiki"].corr(
        tablo["onceki_96"]
    )

    print("\n", isletme)
    print("1 kayit once korelasyon:", round(r_1, 4))
    print("96 kayit once korelasyon:", round(r_96, 4))

    # 4. Iki korelasyon grafigi
    fig, eksenler = plt.subplots(
        1, 2, figsize=(12, 5)
    )

    gecikmeler = [
        ("onceki_1", "15 dakika once", r_1),
        ("onceki_96", "96 kayit once", r_96)
    ]

    for ax, (sutun, baslik, r) in zip(
        eksenler, gecikmeler
    ):

        ax.scatter(
            tablo[sutun],
            tablo["simdiki"],
            alpha=0.15,
            s=8
        )

        ax.set_title(
            baslik + f" | r = {r:.3f}"
        )

        ax.set_xlabel("Gecmis tuketim (kWh)")
        ax.set_ylabel("Simdiki tuketim (kWh)")
        ax.grid(alpha=0.2)

    fig.suptitle(
        isletme + " - Pearson Korelasyon Analizi"
    )

    plt.tight_layout()

    # 5. Grafigi kaydet
    plt.savefig(
        "outputs/grafikler/" + grafik_adi,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
