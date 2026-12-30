import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Create Gunadarma official-style circular stamp with paraf/signature
fig, ax = plt.subplots(figsize=(4, 4), dpi=300)
ax.set_xlim(-50, 50)
ax.set_ylim(-50, 50)
ax.axis('off')

STAMP_COLOR = '#662D91' # Gunadarma Signature Purple
ALPHA = 0.82

# Outer double circle
c_outer = patches.Circle((0, 0), 45, edgecolor=STAMP_COLOR, facecolor='none', linewidth=2.5, alpha=ALPHA)
c_inner = patches.Circle((0, 0), 41.5, edgecolor=STAMP_COLOR, facecolor='none', linewidth=1.2, alpha=ALPHA)
c_center = patches.Circle((0, 0), 25, edgecolor=STAMP_COLOR, facecolor='none', linewidth=1.2, alpha=ALPHA)

ax.add_patch(c_outer)
ax.add_patch(c_inner)
ax.add_patch(c_center)

# Circular text for UNIVERSITAS GUNADARMA (top arc)
def draw_curved_text(ax, text, r, theta_start, theta_end, is_top=True):
    n = len(text)
    thetas = np.linspace(theta_start, theta_end, n)
    for char, theta in zip(text, thetas):
        x = r * np.cos(np.radians(theta))
        y = r * np.sin(np.radians(theta))
        rot = theta - 90 if is_top else theta + 90
        ax.text(x, y, char, ha='center', va='center', rotation=rot,
                fontsize=8.5, fontweight='bold', fontfamily='DejaVu Sans',
                color=STAMP_COLOR, alpha=ALPHA)

draw_curved_text(ax, "UNIVERSITAS GUNADARMA", 33, 160, 20, is_top=True)
draw_curved_text(ax, "* BAGIAN SIDANG UJIAN *", 33, 200, 340, is_top=False)

# Center text
ax.text(0, 7, "FIKTI", ha='center', va='center', fontsize=10, fontweight='bold',
        fontfamily='DejaVu Sans', color=STAMP_COLOR, alpha=ALPHA)
ax.text(0, -1, "TERAKREDITASI", ha='center', va='center', fontsize=6, fontweight='bold',
        fontfamily='DejaVu Sans', color=STAMP_COLOR, alpha=ALPHA)
ax.text(0, -9, "UNGGUL", ha='center', va='center', fontsize=7, fontweight='bold',
        fontfamily='DejaVu Sans', color=STAMP_COLOR, alpha=ALPHA)

# Signature / Paraf simulation stroke across the stamp
# A realistic wavy signature in blue-black ink
t = np.linspace(0, 1, 100)
sig_x = -30 + 60 * t + 5 * np.sin(6 * np.pi * t)
sig_y = -10 + 25 * np.sin(3 * np.pi * t) - 5 * t**2

ax.plot(sig_x, sig_y, color='#1A237E', linewidth=1.8, alpha=0.9, zorder=5)
# Add a loop
loop_t = np.linspace(0, 2*np.pi, 50)
ax.plot(5 + 8*np.cos(loop_t), 3 + 12*np.sin(loop_t), color='#1A237E', linewidth=1.8, alpha=0.9, zorder=5)
# Tail flourish
ax.plot([12, 38], [5, -12], color='#1A237E', linewidth=1.6, alpha=0.9, zorder=5)

plt.tight_layout()
plt.savefig(r'c:\xampp\src\SKRIPSI\gambar\stempel_gunadarma.png', transparent=True, dpi=300)
print("Successfully generated stempel_gunadarma.png!")
