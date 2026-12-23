# Yatırım Paneli – otomatik TEFAS fiyatları (ilk entegrasyon)

## GitHub'a yükleme
Bu paketin içeriğini mevcut `yatirim-paneli` deposunun köküne yükleyip mevcut dosyaların üzerine yazın:
- `index.html`
- `style.css`
- `app.js`
- `.github/workflows/update-prices.yml`
- `scripts/update_tefas.py`
- `data/prices.json`

Windows'ta `.github` klasörü gizli olabilir. Dosya Gezgini > Görünüm > Gizli öğeler seçeneğini açın. Klasörün depo köküne `.github/workflows/update-prices.yml` olarak gittiğinden emin olun.

## Otomatik çalışma
GitHub Actions iş akışı hafta içi her gün 17:30 UTC (Türkiye saatiyle 20:30) çalışır; ayrıca Actions sekmesinden elle çalıştırılabilir. `workflow_dispatch` elle başlatmayı sağlar.

İlk sürüm TEFAS fon verisini `tefas-crawler` açık kaynak Python paketinin güncel istemcisi üzerinden alır. TEFAS servis yapısı değişebilir; Actions sekmesinde hata olursa log kontrol edilmelidir. Kodlar: ZPX30 (BYF), AFA (YAT), ZSF (YAT). Fon kodu/ tür eşleşmesi TEFAS'ta doğrulanamazsa ilgili fon için veri yazılmaz; uydurma fiyat üretilmez.

## Uygulama davranışı
Panel `data/prices.json` dosyasını açılışta okur ve fiyatları yerel kayıtlarına ekler. Kullanıcı girişi yapılan işlemler tarayıcıda kalır. Otomatik fiyatlar ortak depodaki JSON'dan gelir.

## Kapsam ve sınırlar
- Bu adım yalnızca TEFAS'taki fon fiyatları içindir.
- Gram altın, USD/TRY, BIST 30 ve hisse fiyatları henüz otomatik değildir; sonraki adımda resmî/açık veri kaynakları ve lisans/erişim koşulları ayrıca bağlanacaktır.
- TCMB EVDS API erişimi için EVDS üyeliği ve API anahtarı gerekir; anahtar tarayıcı koduna veya herkese açık GitHub deposuna konmamalıdır.
- GitHub Actions günlük çalışır; anlık fiyat akışı değildir. İlk çalıştırmadan sonra Actions logunu kontrol edin.
- Yerel işlem verileri cihazlar arasında senkronize olmaz. Bulut veritabanı ayrı aşamadır.
