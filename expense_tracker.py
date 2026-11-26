import sqlite3
from datetime import datetime
from pathlib import Path


class ExpenseTracker:
    """SQLite veri tabanı kullanarak gelir-gider kayıtlarını tutan ve kategori bazlı özet üreten sistem."""

    def __init__(self, db_adi: str = "finans_takip.db"):
        self.db_yolu = Path(db_adi)
        self._tablo_olustur()

    def _baglanti_al(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_yolu)

    def _tablo_olustur(self) -> None:
        with self._baglanti_al() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS islemler (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tur TEXT NOT NULL CHECK(tur IN ('GELIR', 'GIDER')),
                    kategori TEXT NOT NULL,
                    tutar REAL NOT NULL CHECK(tutar > 0),
                    aciklama TEXT,
                    tarih TEXT NOT NULL
                )
                """
            )

    def islem_ekle(self, tur: str, kategori: str, tutar: float, aciklama: str = "") -> None:
        tarih = datetime.now().strftime("%Y-%m-%d %H:%M")
        with self._baglanti_al() as conn:
            conn.execute(
                "INSERT INTO islemler (tur, kategori, tutar, aciklama, tarih) VALUES (?, ?, ?, ?, ?)",
                (tur.upper(), kategori.strip(), float(tutar), aciklama.strip(), tarih),
            )

    def kategori_ozeti(self) -> list[tuple[str, float]]:
        with self._baglanti_al() as conn:
            imlec = conn.execute(
                """
                SELECT kategori, SUM(tutar) as toplam
                FROM islemler
                WHERE tur = 'GIDER'
                GROUP BY kategori
                ORDER BY toplam DESC
                """
            )
            return imlec.fetchall()

    def bakiye_durumu(self) -> dict[str, float]:
        with self._baglanti_al() as conn:
            gelir = conn.execute("SELECT COALESCE(SUM(tutar), 0) FROM islemler WHERE tur = 'GELIR'").fetchone()[0]
            gider = conn.execute("SELECT COALESCE(SUM(tutar), 0) FROM islemler WHERE tur = 'GIDER'").fetchone()[0]
        return {"gelir": gelir, "gider": gider, "net": gelir - gider}

    def son_islemler(self, limit: int = 10) -> list[tuple]:
        with self._baglanti_al() as conn:
            imlec = conn.execute(
                "SELECT id, tur, kategori, tutar, aciklama, tarih FROM islemler ORDER BY id DESC LIMIT ?",
                (limit,),
            )
            return imlec.fetchall()


def menu_calistir() -> None:
    takip = ExpenseTracker()
    while True:
        print("\n--- KİŞİSEL FİNANS VE HARCAMA TAKİP SİSTEMİ ---")
        print("1. Gelir Ekle")
        print("2. Gider Ekle")
        print("3. Bakiye ve Kategori Analizi")
        print("4. Son İşlemleri Listele")
        print("0. Çıkış")
        secim = input("Seçiminiz: ").strip()

        if secim in ("1", "2"):
            tur = "GELIR" if secim == "1" else "GIDER"
            kategori = input("Kategori (Örn: Maaş, Yemek, Ulaşım, Fatura): ")
            tutar = float(input("Tutar (TL): "))
            aciklama = input("Açıklama (İsteğe bağlı): ")
            takip.islem_ekle(tur, kategori, tutar, aciklama)
            print("Kayıt veri tabanına işlendi.")
        elif secim == "3":
            durum = takip.bakiye_durumu()
            print(f"\nToplam Gelir: {durum['gelir']:.2f} TL | Toplam Gider: {durum['gider']:.2f} TL | Net Bakiye: {durum['net']:.2f} TL")
            print("Kategori Bazlı Gider Dağılımı:")
            for kat, top in takip.kategori_ozeti():
                print(f" - {kat}: {top:.2f} TL")
        elif secim == "4":
            for kayit in takip.son_islemler():
                print(f"[{kayit[0]}] {kayit[5]} | {kayit[1]} | {kayit[2]}: {kayit[3]:.2f} TL ({kayit[4]})")
        elif secim == "0":
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
    menu_calistir()
