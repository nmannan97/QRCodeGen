
import qrcode
from PIL import Image, ImageDraw, ImageFont

# ==========================================
# WALLPAPER SETTINGS
# ==========================================

WIDTH = 1290
HEIGHT = 2796

BACKGROUND_COLOR = "#222B39"
QR_COLOR = "black"
QR_BACKGROUND = "white"
TEXT_COLOR = "white"

QR_SIZE = 720
QR_GAP = 160
TOP_MARGIN = 850

OUTPUT_FILE = "iphone_qr_wallpaper.png"

# ==========================================
# USER INPUT
# ==========================================

data1 = input("Enter the first string or URL: ")
data2 = input("Enter the second string or URL: ")

label1 = input("Enter label for first QR code: ")
label2 = input("Enter label for second QR code: ")

# ==========================================
# QR CODE GENERATOR
# ==========================================

def generate_qr(data):
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color=QR_COLOR,
        back_color=QR_BACKGROUND
    ).convert("RGB")

    # Preserve sharp QR code edges
    img = img.resize(
        (QR_SIZE, QR_SIZE),
        Image.Resampling.NEAREST
    )

    return img

# Generate both QR codes
qr1 = generate_qr(data1)
qr2 = generate_qr(data2)

# ==========================================
# CREATE IPHONE WALLPAPER
# ==========================================

wallpaper = Image.new(
    "RGB",
    (WIDTH, HEIGHT),
    BACKGROUND_COLOR
)

draw = ImageDraw.Draw(wallpaper)

# Load font
try:
    font = ImageFont.truetype("arial.ttf", 55)
except OSError:
    font = ImageFont.load_default(size=55)

# Calculate positions
x = (WIDTH - QR_SIZE) // 2

y1 = TOP_MARGIN
y2 = y1 + QR_SIZE + QR_GAP

# Place QR codes
wallpaper.paste(qr1, (x, y1))
wallpaper.paste(qr2, (x, y2))

# Add centered labels
draw.text(
    (WIDTH // 2, y1 + QR_SIZE + 35),
    label1,
    fill=TEXT_COLOR,
    font=font,
    anchor="mt"
)

draw.text(
    (WIDTH // 2, y2 + QR_SIZE + 35),
    label2,
    fill=TEXT_COLOR,
    font=font,
    anchor="mt"
)

# ==========================================
# SAVE AND DISPLAY WALLPAPER
# ==========================================

wallpaper.save(OUTPUT_FILE)
wallpaper.show()

print("\nWallpaper generated successfully!")
print(f"Saved as: {OUTPUT_FILE}")
print(f"Resolution: {WIDTH} x {HEIGHT}")
