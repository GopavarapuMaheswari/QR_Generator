import qrcode
import os

def generate_qr(product_name, price, qr_code):
    data = f"Product: {product_name}\nPrice: €{price:.2f}\nCode: {qr_code}"
    img = qrcode.make(data)
    output_dir = os.path.join(os.path.dirname(__file__), "../assets/qr_codes")
    os.makedirs(output_dir, exist_ok=True)
    img_path = os.path.join(output_dir, f"{qr_code}.png")
    img.save(img_path)
    print(f"✅ QR saved: {img_path}")
