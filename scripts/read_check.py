with open(r'C:\Users\PC\.gemini\antigravity\brain\d5a03335-a76d-456e-8d0d-79a5de741ddd\gdoc_check.txt', 'r', encoding='utf-16') as f:
    text = f.read()

print("Length of gdoc_check:", len(text))
print("First 500 chars:")
print(text[:500])
