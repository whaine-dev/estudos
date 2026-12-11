import qrcode
from PIL import Image

ssid = "SIDRAKE(VENTURA.NET)_...5G"
password = "180202Swlu@#"
security = "WPA"

wifi_data = f"WIFI:T:{security};S:{ssid};P:{password};;"

img = qrcode.make(wifi_data)
img.save("wifi_qr.png")

Image.open("wifi_qr.png").show()

print("QR Code do Wi-Fi gerado com sucesso!")