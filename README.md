# Expense Tracker — SQLite Veri Tabanlı Finans & Harcama Analiz Sistemi

Python ve gömülü **SQLite (`sqlite3`)** veri tabanı motoru kullanılarak geliştirilmiş, kişisel gelir-gider hareketlerini kalıcı olarak depolayan ve SQL sorgularıyla kategori bazlı harcama analizi üreten konsol uygulamasıdır.

### 🚀 Özellikler
- **İlişkisel Veri Tabanı Mimarisi:** `CHECK` kısıtlamaları ve otomatik birincil anahtar yapısıyla veri bütünlüğünü koruyan SQLite şeması.
- **SQL Agregasyon ve Raporlama:** `GROUP BY`, `SUM` ve `COALESCE` sorguları ile kategori bazlı gider dağılımı ve net bakiye hesaplaması.
- **Güvenli Veri İşleme:** SQL enjeksiyonuna karşı parametreli sorgu yapısı ve bağlam yöneticisi (`with`) ile otomatik bağlantı yönetimi.
- **Sıfır Harici Bağımlılık:** Python standart kütüphaneleri ile kurulum gerektirmeden doğrudan çalışır.

### ▶️ Kullanım
```bash
python expense_tracker.py
