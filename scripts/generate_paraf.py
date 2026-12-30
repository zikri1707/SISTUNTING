import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(2.5, 1.2), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 5)
ax.axis('off')

# Elegant realistic advisor signature stroke in dark blue ink
t = np.linspace(0, 1, 100)
x = 1.5 + 7 * t
y = 2.5 + 1.2 * np.sin(4 * np.pi * t) * np.exp(-t)

ax.plot(x, y, color='#0D47A1', linewidth=1.8, alpha=0.92)
# Loop
loop_t = np.linspace(0, 2*np.pi, 50)
ax.plot(3.5 + 0.8*np.cos(loop_t), 2.8 + 1.3*np.sin(loop_t), color='#0D47A1', linewidth=1.8, alpha=0.92)
# Sharp bottom flick
ax.plot([4.2, 5.0, 7.5], [2.2, 0.8, 1.2], color='#0D47A1', linewidth=1.6, alpha=0.92)

plt.tight_layout()
plt.savefig(r'c:\xampp\src\SKRIPSI\gambar\paraf_pembimbing.png', transparent=True, dpi=300)
print("Saved paraf_pembimbing.png!")
