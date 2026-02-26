# UI Wireframe Açıklaması

## Genel Yerleşim
- **Sol sabit menü:** Dashboard, AI Asistan, Hastalar, Laboratuvar, Literatür, Ayarlar.
- **Üst bar:** Klinik seçici, global arama, bildirimler, kullanıcı profili.
- **Ana içerik:** Kart bazlı grid, Apple tarzı boşluklu/minimal tasarım.

## Dashboard
- Üstte 4 KPI kartı:
  - Günlük hasta sayısı
  - Kritik vaka sayısı
  - Aşılama hatırlatmaları
  - Obezite riskli hasta sayısı
- Alt bölüm:
  - Sol: Son kritik alarmlar + kırmızı bayrak animasyonlu liste
  - Sağ: Son laboratuvar trend grafiği

## AI Asistan Ekranı
- **Sol panel (chat):** Mesaj geçmişi, prompt girişi, hızlı klinik şablonlar.
- **Sağ panel (öneri):** Structured JSON sonucu kartlar halinde (diferansiyeller/testler/aciliyet).
- Alt aksiyonlar:
  - "PDF olarak indir"
  - "Hasta sahibine dönüştür"
  - "Acil Müdahale Algoritması"

## Hasta Kartı
- Sekmeler: Genel Bilgi, Visit Geçmişi, Lab Trendleri, Aşı Takvimi, Obezite Takibi.
- Obezite modülü: BCS skoru zaman çizgisi + risk seviyesi etiketi.

## Dark Mode
- Arka plan `#0B1020`
- Kartlar `#111827`
- Vurgu rengi: medikal mavi + kritik kırmızı.
