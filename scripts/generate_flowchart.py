import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Set figure size and resolution
fig, ax = plt.subplots(figsize=(8.5, 14.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 168)
ax.axis('off')

# Style constants matching user reference
FONT_FAMILY = 'Times New Roman'
LINE_COLOR = '#000000'
LINE_WIDTH = 1.3

def draw_oval(ax, cx, cy, w, h, text, font_weight='bold'):
    oval = patches.Ellipse((cx, cy), w, h, edgecolor=LINE_COLOR, facecolor='#FFFFFF', linewidth=LINE_WIDTH, zorder=3)
    ax.add_patch(oval)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=12, fontweight=font_weight, fontfamily=FONT_FAMILY, color='#000000', zorder=4)

def draw_parallelogram(ax, cx, cy, w, h, text, slant=4.5):
    half_w = w / 2
    half_h = h / 2
    pts = [
        [cx - half_w + slant, cy - half_h],
        [cx + half_w + slant, cy - half_h],
        [cx + half_w - slant, cy + half_h],
        [cx - half_w - slant, cy + half_h]
    ]
    poly = patches.Polygon(pts, closed=True, edgecolor=LINE_COLOR, facecolor='#FFFFFF', linewidth=LINE_WIDTH, zorder=3)
    ax.add_patch(poly)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=11, fontfamily=FONT_FAMILY, color='#000000', zorder=4)

def draw_rect(ax, cx, cy, w, h, text, facecolor='#FFFFFF', edgecolor=LINE_COLOR, text_color='#000000', font_weight='normal'):
    half_w = w / 2
    half_h = h / 2
    rect = patches.Rectangle((cx - half_w, cy - half_h), w, h, edgecolor=edgecolor, facecolor=facecolor, linewidth=LINE_WIDTH, zorder=3)
    ax.add_patch(rect)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=11, fontweight=font_weight, fontfamily=FONT_FAMILY, color=text_color, zorder=4)

def draw_diamond(ax, cx, cy, w, h, text):
    half_w = w / 2
    half_h = h / 2
    pts = [
        [cx, cy + half_h],
        [cx + half_w, cy],
        [cx, cy - half_h],
        [cx - half_w, cy]
    ]
    poly = patches.Polygon(pts, closed=True, edgecolor=LINE_COLOR, facecolor='#FFFFFF', linewidth=LINE_WIDTH, zorder=3)
    ax.add_patch(poly)
    ax.text(cx, cy, text, ha='center', va='center', fontsize=11, fontfamily=FONT_FAMILY, color='#000000', zorder=4)

def draw_cylinder(ax, cx, cy, w, h, text, facecolor='#EBF3FE', edgecolor='#3572B0', text_color='#0D3C75'):
    half_w = w / 2
    half_h = h / 2
    ry = h * 0.22
    y_top = cy + half_h - ry
    y_bot = cy - half_h + ry
    
    # 50 points along bottom arc
    theta = np.linspace(0, np.pi, 60)
    arc_x = cx + half_w * np.cos(theta)
    arc_y = y_bot - ry * np.sin(theta)
    
    # Body points: left-top -> down to left-bot -> arc to right-bot -> up to right-top
    body_x = np.concatenate([[cx - half_w], arc_x[::-1], [cx + half_w]])
    body_y = np.concatenate([[y_top], arc_y[::-1], [y_top]])
    
    body = patches.Polygon(np.column_stack([body_x, body_y]), closed=True,
                           facecolor=facecolor, edgecolor=edgecolor, linewidth=LINE_WIDTH, zorder=2)
    ax.add_patch(body)
    
    # Top ellipse
    top = patches.Ellipse((cx, y_top), w, 2 * ry, facecolor=facecolor, edgecolor=edgecolor, linewidth=LINE_WIDTH, zorder=3)
    ax.add_patch(top)
    
    ax.text(cx, cy - ry * 0.35, text, ha='center', va='center', fontsize=11, fontweight='bold', fontfamily=FONT_FAMILY, color=text_color, zorder=4)

def draw_arrow(ax, x1, y1, x2, y2):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=LINE_COLOR, lw=LINE_WIDTH, mutation_scale=15),
                zorder=2)

cx = 43  # Center X for vertical alignment
w_box = 53
h_box = 6.4

# 1. Mulai
draw_oval(ax, cx, 161, 25, 5.8, "Mulai")
draw_arrow(ax, cx, 158.1, cx, 153.2)

# 2. Identifikasi Masalah & Studi Literatur
draw_rect(ax, cx, 150, w_box, h_box, "Identifikasi Masalah & Studi Literatur")
draw_arrow(ax, cx, 146.8, cx, 141.6)

# 3. Data Masukan (Parallelogram)
draw_parallelogram(ax, cx, 138.4, w_box, h_box, "Data Antropometri Balita (Data Mentah)", slant=4.5)
draw_arrow(ax, cx, 135.2, cx, 130)

# 4. Pemeriksaan Kelayakan Data
draw_rect(ax, cx, 126.8, w_box, h_box, "Pemeriksaan Kelengkapan & Konsistensi Data")
draw_arrow(ax, cx, 123.6, cx, 117.8)

# 5. Decision Diamond
draw_diamond(ax, cx, 113.2, 34, 9.2, "Lolos Validasi Data?")

# Decision branches:
# Branch Tidak -> Data Dieliminasi (Right)
draw_arrow(ax, cx + 17, 113.2, 79, 113.2)
ax.text((cx + 17 + 79) / 2, 114.7, "Tidak", ha='center', fontsize=10.5, fontweight='bold', fontfamily=FONT_FAMILY, color='#000000')
draw_rect(ax, 88.5, 113.2, 19, 6.2, "Data Dieliminasi", facecolor='#FCE8E6', edgecolor='#C5221F', text_color='#A51D24', font_weight='bold')

# Branch Ya -> Down
draw_arrow(ax, cx, 108.6, cx, 103)
ax.text(cx + 1.8, 106, "Ya", fontsize=10.5, fontweight='bold', fontfamily=FONT_FAMILY, color='#000000')

# 6. Partisi Data
draw_rect(ax, cx, 99.8, w_box, h_box, "Pembagian Partisi Data (Stratified Split 80:20)")
draw_arrow(ax, cx, 96.6, cx, 91.4)

# 7. Pra-pemrosesan Data & SMOTE-NC
draw_rect(ax, cx, 88.2, w_box, h_box, "Pra-pemrosesan & Penyeimbangan Kelas (SMOTE-NC)")
draw_arrow(ax, cx, 85.0, cx, 79.8)

# 8. Pelatihan Model Komparatif
draw_rect(ax, cx, 76.6, w_box, h_box, "Pelatihan Model Dasar (Random Forest & XGBoost)")
draw_arrow(ax, cx, 73.4, cx, 68.2)

# 9. Pembentukan Stacking Ensemble
draw_rect(ax, cx, 65.0, w_box, h_box, "Pembentukan Model Stacking Ensemble Learning")
draw_arrow(ax, cx, 61.8, cx, 56.6)

# 10. Evaluasi Kinerja Model
draw_rect(ax, cx, 53.4, w_box, h_box, "Evaluasi Kinerja Model & Analisis Fitur (Test Set)")
draw_arrow(ax, cx, 50.2, cx, 45.2)

# 11. Model & Data Hasil Terverifikasi (Cylinder)
draw_cylinder(ax, cx, 39.8, 48, 8.8, "Model & Hasil Klasifikasi Terverifikasi")
# Start arrow at the exact bottom of the cylinder curve
y_cylinder_bot = 39.8 - 4.4 + 8.8 * 0.22 - 8.8 * 0.22  # which is 35.4
draw_arrow(ax, cx, 35.4, cx, 26.2)

# 12. Selesai
draw_oval(ax, cx, 23.3, 25, 5.8, "Selesai")

plt.tight_layout()
plt.savefig(r"c:\xampp\src\SKRIPSI\gambar\kerangka_kerja_flowchart.png", bbox_inches='tight', dpi=300, facecolor='#FFFFFF')
print("Successfully generated flowchart image with Times New Roman and realistic cylinder.")
