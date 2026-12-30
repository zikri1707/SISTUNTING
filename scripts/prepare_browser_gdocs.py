"""
Generate clean Google-Docs-pasteable HTML for Bab 1-5 and stage PNGs for browser upload.
"""
import os
import re
import shutil
import html as html_lib

BASE_DIR = r"c:\xampp\src\SKRIPSI"
BRAIN_DIR = r"C:\Users\PC\.gemini\antigravity\brain\a4372381-ea2c-462b-9ba0-d834396d20d3"
REF_DIR = os.path.join(BRAIN_DIR, "browser_sandbox", "references")
UPL_DIR = os.path.join(BRAIN_DIR, "browser_sandbox", "uploads")
os.makedirs(REF_DIR, exist_ok=True)
os.makedirs(UPL_DIR, exist_ok=True)

# Stage 3 PNG diagrams in uploads/
for img_name in ["crisp_dm_stunting.png", "uml_usecase_sistunting.png", "mockup_antarmuka_sistunting.png"]:
    src = os.path.join(BASE_DIR, "gambar", img_name)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(UPL_DIR, img_name))

def clean_math(text):
    text = text.replace(r"\text{-score}", "-score")
    text = text.replace(r"\text{score}", "score")
    text = text.replace(r"\text{ideal}", "ideal")
    text = text.replace(r"\text{ukur}", "ukur")
    text = text.replace(r"\text{Mean}", "Mean")
    text = text.replace(r"\text{SD}", "SD")
    text = text.replace(r"\text{df}", "df")
    text = text.replace(r"\text{minoritas}", "minoritas")
    text = text.replace(r"\text{neighbors}", "neighbors")
    text = text.replace(r"\text{train}", "train")
    text = text.replace(r"\text{meta}", "meta")
    text = text.replace(r"\text{macro}", "macro")
    text = text.replace(r"\operatorname{median}", "median")
    text = text.replace(r"\operatorname{argmax}", "argmax")
    text = text.replace(r"\times", "×").replace(r"\pm", "±")
    text = text.replace(r"\le", "≤").replace(r"\ge", "≥")
    text = text.replace(r"\alpha", "α").replace(r"\chi^2", "χ²")
    text = text.replace(r"\mu", "μ").replace(r"\sigma", "σ")
    text = text.replace(r"{,}", ",").replace("$", "").replace("\\,", " ")
    text = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", r"(\1) / (\2)", text)
    return text.strip()

def md_inline_to_html(text):
    text = html_lib.escape(clean_math(text))
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*]+?)\*", r"<i>\1</i>", text)
    text = re.sub(r"`([^`]+?)`", r"<span style='font-family:Courier New;font-size:11pt'>\1</span>", text)
    return text

def md_to_html_body(md_path, prefix=""):
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i].strip()
        if not line or line in ("---", "***", "___"):
            i += 1
            continue
        m_img = re.match(r"^!\[(.*?)\]\((.*?)\)$", line)
        if m_img:
            alt = html_lib.escape(m_img.group(1))
            fname = os.path.basename(m_img.group(2))
            out.append(f"<p style='text-align:center;font-family:Times New Roman;font-size:10pt;color:#555;'>[GAMBAR: {fname} — {alt}]</p>")
            i += 1
            continue
        if line.startswith("# "):
            t = line[2:].strip()
            if i + 1 < n and lines[i+1].strip().isupper():
                t = f"{t}<br>{lines[i+1].strip()}"
                i += 1
            elif prefix and not t.startswith("BAB"):
                t = f"{prefix}<br>{t}"
            out.append(f"<h1 style='text-align:center;font-family:Times New Roman;font-size:14pt;font-weight:bold;'>{t}</h1>")
            i += 1
            continue
        if line.startswith("## "):
            out.append(f"<h2 style='font-family:Times New Roman;font-size:12pt;font-weight:bold;'>{md_inline_to_html(line[3:].strip())}</h2>")
            i += 1
            continue
        if line.startswith("### "):
            out.append(f"<h3 style='font-family:Times New Roman;font-size:12pt;font-weight:bold;'>{md_inline_to_html(line[4:].strip())}</h3>")
            i += 1
            continue
        if line.startswith("|") and line.endswith("|"):
            t_lines = []
            while i < n and lines[i].strip().startswith("|") and lines[i].strip().endswith("|"):
                t_lines.append(lines[i].strip())
                i += 1
            if len(t_lines) >= 3:
                hdrs = [c.strip() for c in t_lines[0].strip("|").split("|")]
                out.append("<table border='1' cellspacing='0' cellpadding='4' style='border-collapse:collapse;width:100%;font-family:Times New Roman;font-size:10pt;'>")
                out.append("<tr style='background-color:#F2F2F2;font-weight:bold;text-align:center;'>" + "".join(f"<th>{md_inline_to_html(h)}</th>" for h in hdrs) + "</tr>")
                for rl in t_lines[2:]:
                    cells = [c.strip() for c in rl.strip("|").split("|")]
                    while len(cells) < len(hdrs):
                        cells.append("—")
                    out.append("<tr>" + "".join(f"<td>{md_inline_to_html(c)}</td>" for c in cells[:len(hdrs)]) + "</tr>")
                out.append("</table><p></p>")
            continue
        if line.startswith("$$"):
            mbuf = [line.strip("$")]
            if not line.endswith("$$") or len(line) <= 2:
                i += 1
                while i < n and not lines[i].strip().endswith("$$"):
                    mbuf.append(lines[i].strip())
                    i += 1
                if i < n:
                    mbuf.append(lines[i].strip().strip("$"))
            out.append(f"<p style='text-align:center;font-family:Times New Roman;font-size:11pt;font-style:italic;'>{html_lib.escape(clean_math(' '.join(mbuf)))}</p>")
            i += 1
            continue
        if line.startswith("* ") or line.startswith("- ") or re.match(r"^\d+\.\s+", line):
            txt = "• " + line[2:].strip() if (line.startswith("* ") or line.startswith("- ")) else line
            out.append(f"<p style='text-align:justify;font-family:Times New Roman;font-size:12pt;line-height:1.5;margin-left:24pt;'>{md_inline_to_html(txt)}</p>")
            i += 1
            continue
        if line.startswith("**Tabel ") and line.endswith("**"):
            out.append(f"<p style='font-family:Times New Roman;font-size:11pt;font-weight:bold;'>{md_inline_to_html(line)}</p>")
            i += 1
            continue
        buf = [line]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith("#") or nxt.startswith("|") or nxt.startswith("![")
                or nxt.startswith("* ") or nxt.startswith("- ") or nxt.startswith("$$")
                or nxt in ("---", "***", "___") or re.match(r"^\d+\.\s+", nxt)):
                break
            buf.append(nxt)
            i += 1
        out.append(f"<p style='text-align:justify;font-family:Times New Roman;font-size:12pt;line-height:1.5;text-indent:28pt;'>{md_inline_to_html(' '.join(buf))}</p>")
    return "\n".join(out)

parts = []
for fn, pfx in [("bab3-metodologi.md", "BAB III"), ("bab4-hasil-dan-pembahasan.md", "BAB IV"), ("bab5-penutup.md", "BAB V")]:
    parts.append(md_to_html_body(os.path.join(BASE_DIR, "chapters", fn), pfx))

html_doc = "<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>\n" + "\n<hr>\n".join(parts) + "\n</body></html>"
with open(os.path.join(REF_DIR, "bab3_4_5.html"), "w", encoding="utf-8") as f:
    f.write(html_doc)
print("Generated:", os.path.join(REF_DIR, "bab3_4_5.html"))
