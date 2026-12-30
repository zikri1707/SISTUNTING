from pypdf import PdfReader

reader = PdfReader(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\.user_uploaded\media_1794362162592_d7b76b10.pdf')
page21 = reader.pages[20]
print(f"Page 21 images: {len(page21.images)}")
for i, img in enumerate(page21.images):
    print(f"Page 21 Image {i}: name={img.name}, size={len(img.data)} bytes")
