"""
Run this ONCE to create a placeholder logo.png.
Requires Pillow:  pip install Pillow
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 256
img = Image.new("RGB", (W, H), color="#0d6efd")
draw = ImageDraw.Draw(img)

# Draw a white rounded rectangle border
draw.rectangle([16, 16, W - 16, H - 16], outline="white", width=6)

# Try a default font, fall back to default bitmap font
try:
    font = ImageFont.truetype("arial.ttf", 120)
except Exception:
    font = ImageFont.load_default()

# Draw "B" in the center
text = "B"
bbox = draw.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
draw.text(
    ((W - tw) / 2, (H - th) / 2 - 10),
    text, fill="white", font=font,
)

img.save("app/static/images/logo.png")
print("✅ Created app/static/images/logo.png")