# NBA Lineup Analytics (Houston Rockets)

Python (`nba_api`, `pandas`, `matplotlib`) kullanarak NBA beşli (5-man lineup) performansını inceleyen bir spor analitiği çalışmasıdır. İlk aşamada **Houston Rockets**'ın 2025-26 normal sezon beşli verileri odak noktasına alınmıştır.

## Proje Amacı

Tekil oyuncu istatistikleri veya tek bir şut yüzdesiyle yetinmek yerine, beşli kombinasyonlarının sahadaki net etkisini ve şut/top kontrolü/çizgiye gitme davranışlarını birlikte değerlendirmeyi amaçlar:

- **Yerel veri önbellekleme:** `nba_api` üzerinden çekilen beşli istatistiklerini yerel bir CSV dosyasına (`rockets_lineups_raw.csv`) kaydederek tekrar tekrar sunucuya istek atmadan hızlı analiz yapılmasını sağlar.
- **Örneklem gürültüsünü azaltma:** Kısa süreli kadro denemelerinin yarattığı uç değerleri sınırlamak için varsayılan olarak en az **40 dakika** (`MIN >= 40`) birlikte oynamış beşlileri filtreler.
- **Görsel karşılaştırma:** Beşlilerin dakika başına `+/-` değerini ve `eFG%` bilgisini yatay çubuk grafiği (`rockets_lineup_efficiency.png`) olarak sunar.

## Hesaplanan Metrikler

`LeagueDashLineups` (`Base`, `Totals`) çıktısındaki beşli istatistikleri üzerinden şu metrikler hesaplanır:

- **Dakika Başına +/- (`PM_per_Min`):** PLUS_MINUS / MIN — Beşlinin sahada kaldığı her dakikada takıma sağladığı net skor farkı.
- **Efektif Şut Yüzdesi (`eFG%`):** ((FGM + 0.5 * FG3M) / FGA) * 100 — Üç sayılık isabetlerin %50 ek puan değerini şut verimliliğine dahil eder.
- **Top Kaybı Oranı (`TOV%`):** (TOV / (FGA + 0.44 * FTA + TOV)) * 100 — Tahmini hücum pozisyonu başına top kaybı yüzdesi.
- **Serbest Atış Oranı (`FTr`):** FTA / FGA — Saha içi şut denemesi başına çizgiye gitme sıklığı.

## Kurulum ve Çalıştırma

1. Depoyu klonla ve proje dizinine geç:
   ```bash
   git clone [https://github.com/alper35kiyici-byte/nba-lineup-analytics.git](https://github.com/alper35kiyici-byte/nba-lineup-analytics.git)
   cd nba-lineup-analytics