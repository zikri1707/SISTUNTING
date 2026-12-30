from pypdf import PdfReader

reader = PdfReader(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\.user_uploaded\media_1794362162592_d7b76b10.pdf')
print("Total pages:", len(reader.pages))

# Check page 19 (index 18)
page19 = reader.pages[18]
print(f"Page 19 images: {len(page19.images)}")
for i, img in enumerate(page19.images):
    print(f"Image {i}: name={img.name}, size={len(img.data)} bytes")
    with open(r'c:\xampp\src\SKRIPSI\gambar\logo_gunadarma.png', 'wb') as f:
        f.write(img.data)
    print("Saved logo_gunadarma.png!")
