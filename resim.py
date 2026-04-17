from PIL import Image, ImageDraw

# Dosya yolları
input_file = r"C:\Users\EYMEN\OneDrive\Masaüstü\x.png"  # İşaret çizgileri eklemek istediğiniz resim
output_file = r"C:\Users\EYMEN\OneDrive\Masaüstü\cizgili_resim.png"  # Kaydedilecek dosyanın tam yolu

# Resmi aç
image = Image.open(input_file)
width, height = image.size

# Çizim yapmak için bir Draw nesnesi oluştur
draw = ImageDraw.Draw(image)

# Izgara ayarları
rows = 10  # Yatay bölme sayısı
cols = 10  # Dikey bölme sayısı

# Dikey çizgiler
for i in range(1, cols):
    x = i * (width // cols)
    draw.line([(x, 0), (x, height)], fill="red", width=2)

# Yatay çizgiler
for i in range(1, rows):
    y = i * (height // rows)
    draw.line([(0, y), (width, y)], fill="red", width=2)

# İşaret çizgileri olan resmi kaydet
image.save(output_file)
print(f"Işaret çizgileri eklendi ve kaydedildi: {output_file}")
