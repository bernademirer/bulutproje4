# 3522 Bulut Bilişim Dersi
## IoT ve Akıllı Şehir Uygulaması

###  Proje Amacı ve Kapsamı
Bu projenin temel amacı; IoT cihazları üzerinden veri toplama, bu verileri bulut platformlarına güvenli bir şekilde iletme ve akıllı şehir senaryoları üzerinde gerçek zamanlı analiz etme süreçlerini uygulamalı olarak öğrenmektir. Çalışma kapsamında, karmaşık donanım kurulumlarından kaçınılarak bulut bilişimin nesnelerin interneti (IoT) ekosistemindeki cihaz yönetimi, veri işleme ve bulut entegrasyonu başlıklarının kavranması hedeflenmektedir.

## Sistem Mimarisi ve Bulut Bileşenleri
### 1. Uç Cihaz Simülasyon Katmanı (Python IoT Client)
* Fiziksel donanım karmaşasından kaçınmak amacıyla Akıllı Şehir senaryosuna uygun telemetri paketleri üreten Python tabanlı bir simülatör geliştirilmiştir.
* Bu simülatör rastgele veya belirli senaryolara bağlı olarak; `sensor_id`, `timestamp`, `sicaklik`, `nem`, `vehicle_count` (araç sayısı), `average_speed_kmh` (ortalama hız) ve `traffic_status` (trafik yoğunluk durumu) verilerini içeren JSON paketleri üretir.

### 2. Cihaz Yönetimi ve Mesajlaşma Katmanı (AWS IoT Core)
* Üretilen telemetri verileri, IoT dünyasının standart hafif iletişim protokolü olan **MQTT** vasıtasıyla buluta iletilir.
* AWS IoT Core üzerinde sanal bir cihaz nesnesi (Thing) tanımlanmış, cihazın buluta güvenli bağlanabilmesi için X.509 sertifikaları ve şifreleme anahtarları (Private/Public Key) entegre edilmiştir.

### 3. Sunucusuz İşlem ve Analitik Katmanı (AWS Lambda & CloudWatch)
* AWS IoT Core üzerinde oluşturulan kural motoru (Rules Engine) sayesinde, gelen tüm MQTT mesajları anlık olarak **AWS Lambda** fonksiyonuna yönlendirilir.
* Sunucusuz (Serverless) mimaride çalışan Lambda fonksiyonu, gelen ham verileri işler, doğrular ve analiz eder.
* Analiz edilen tüm loglar ve telemetri geçmişi **AWS CloudWatch** üzerinde gerçek zamanlı olarak izlenebilir grafik panellerine (Monitor) dönüştürülür.

## Fonksiyonel Özellikler

1. **Güvenli MQTT Bağlantısı:** X.509 sertifikasyon altyapısı ile uç cihaz ve AWS bulutu arasında uçtan uca şifreli veri aktarımı.
2. **Dinamik Telemetri Üretimi:** Akıllı şehir trafiğini ve çevre koşullarını simüle eden esnek veri paketi yapısı.
3. **Sunucusuz Veri İşleme:** Altyapı veya sunucu yönetimi gerektirmeyen, tamamen tetikleme tabanlı çalışan AWS Lambda mimarisi.
4. **Gerçek Zamanlı İzleme (Monitoring):** Bağlantı başarı oranlarının, gelen mesaj sayılarının ve telemetri verilerinin AWS konsolu üzerinden grafiksel olarak takibi.


