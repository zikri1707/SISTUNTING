from pypdf import PdfReader

reader = PdfReader(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\.user_uploaded\media_1794362162592_d7b76b10.pdf')
page21 = reader.pages[20]
img = page21.images[0]
with open(r'c:\xampp\src\SKRIPSI\gambar\page21_img.jpg', 'wb') as f:
    f.write(img.data)
print("Saved page21_img.jpg")
