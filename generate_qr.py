

import qrcode


payload = "MODEL_WIFI_LOGIN_QR_CODE"


qr = qrcode.QRCode(
    version=1, 
    error_correction=qrcode.constants.ERROR_CORRECT_H, 
    box_size=10, 
    border=4, 
)


qr.add_data(payload)
qr.make(fit=True)


img = qr.make_image(fill_color="black", back_color="white")


filename = "capmeter_280WTAP_invisible.png"
img.save(filename)

print(f"Success! Your completely invisible QR code was saved as {filename}")
