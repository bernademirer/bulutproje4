import time
import json
import random
import ssl
import os
import paho.mqtt.client as mqtt

# -------------------------------------------------------------------------
# AWS IoT Core Bağlantı Ayarları
# -------------------------------------------------------------------------
AWS_ENDPOINT = "atby8bl5k3f5v-ats.iot.eu-north-1.amazonaws.com"
PORT = 8883
TOPIC = "akillisehir/sensor/veri"

CA_PATH = "rootCA.pem"
CERT_PATH = "cert.pem.crt"
KEY_PATH = "private.pem"

# 🔍 OTOMATİK DOSYA KONTROLÜ (Hatanın sebebini bulalım)
eksik_dosya = False
for dosya in [CA_PATH, CERT_PATH, KEY_PATH]:
    if not os.path.exists(dosya):
        print(f"⚠️ KRİTİK HATA: '{dosya}' dosyası klasörde BULUNAMADI!")
        eksik_dosya = True

if eksik_dosya:
    print("🛑 Lütfen yukarıda eksik denilen dosyanın adını veya yerini kontrol edin, ardından kodu tekrar çalıştırın.")
    exit()

def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        print("✅ AWS IoT Core Bulutuna MQTT ile Güvenli Bağlantı Sağlandı!")
    else:
        print(f"❌ Bağlantı Başarısız! Hata Kodu: {rc}")

# Yeni MQTT v2 uyarısını engellemek için akıllı başlatma
try:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="AkilliSehirSensoru")
except AttributeError:
    client = mqtt.Client(client_id="AkilliSehirSensoru")

client.on_connect = on_connect

client.tls_set(
    ca_certs=CA_PATH,
    certfile=CERT_PATH,
    keyfile=KEY_PATH,
    cert_reqs=ssl.CERT_REQUIRED,
    tls_version=ssl.PROTOCOL_TLSv1_2,
    ciphers=None
)

print("🔗 AWS Stockholm (eu-north-1) bulutuna bağlanılıyor...")
client.connect(AWS_ENDPOINT, PORT, keepalive=60)
client.loop_start()

try:
    print("🚀 Akıllı Şehir IoT Simülatörü Aktif. Durdurmak için Ctrl+C yapın.")
    while True:
        payload = {
            "sensor_id": "ANK-SMART-01",
            "timestamp": int(time.time()),
            "sicaklik": round(random.uniform(18.0, 31.0), 2),
            "nem": round(random.uniform(35.0, 70.0), 2),
            "vehicle_count": random.randint(5, 85),
            "average_speed_kmh": random.randint(20, 90),
            "traffic_status": random.choice(["FLOWING", "MODERATE", "CONGESTED"])
        }
        json_data = json.dumps(payload)
        client.publish(TOPIC, json_data, qos=1)
        print(f"📤 Buluta Gönderilen Veri: {json_data}")
        time.sleep(5)
except KeyboardInterrupt:
    print("\n🛑 Simülasyon kapatıldı.")
    client.loop_stop()
    client.disconnect()