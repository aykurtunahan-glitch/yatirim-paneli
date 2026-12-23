# Yatırım Paneli – ilk sürüm

## Çalıştırma
- `index.html` dosyasını tarayıcıda açın veya GitHub Pages'e yükleyin.
- Grafikler için internet bağlantısı gerekir (Chart.js CDN).
- Veriler şu anda kullanılan tarayıcının `localStorage` alanında tutulur.

## CSV biçimleri
İşlemler CSV (başlık satırı ardından):
`tarih;enstruman;islem;adet;fiyat;masraf`
Örnek:
`2026-12-23;ZPX30;Alış;10;188.15;2.50`

Fiyat CSV:
`tarih;enstruman;fiyat;kaynak`
Örnek:
`2026-12-23;ZPX30;188.15;TEFAS`

Tarih biçimi `YYYY-MM-DD` olmalı. CSV aktarımında sütun sırası korunmalı.

## Önemli sınırlamalar
- Bu sürüm banka hesabına bağlanmaz ve otomatik fiyat API'si henüz entegre değildir.
- Fiyatlar CSV veya form ile girilir; otomatik veri sağlayıcı entegrasyonu sonraki aşamadır.
- Tarayıcı yerel depolaması cihazlar arasında senkronize olmaz. GitHub Pages yalnızca barındırma sağlar; bulut senkronizasyonu için Supabase gibi bir veritabanı ayrıca yapılandırılmalıdır.
- Alternatif karşılaştırma basit birikim senaryosudur; satış, temettü yeniden yatırımı, vergi, masraf ve enflasyon düzeltmesi kapsam dışıdır.
- Gerçek para yatırımı kararı için değil, kayıt ve analiz amaçlıdır.

## Yayınlama (ücretsiz başlangıç)
1. GitHub'da boş bir repository oluşturun.
2. Bu klasördeki dosyaları repository köküne yükleyin.
3. Settings → Pages → Deploy from a branch → `main` / root seçin.
4. Verilerinizi düzenli olarak JSON yedeğiyle indirin.

## Güvenlik
Banka parolası, API gizli anahtarı veya kişisel finansal erişim bilgisi bu statik uygulamaya yazılmamalıdır.
