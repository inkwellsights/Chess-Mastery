# OCR an image-only PDF page by page with Tesseract. Resumable. Private output (never publish).
# python ocr_book.py "<pdf>" <outdir> [first_page] [last_page]
import os, subprocess, sys
import fitz

TESS = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
pdf, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
d = fitz.open(pdf)
a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
b = int(sys.argv[4]) if len(sys.argv) > 4 else d.page_count - 1
env = dict(os.environ, OMP_THREAD_LIMIT='4')
for i in range(a, b + 1):
    txt = os.path.join(out, f'p{i:04d}.txt')
    if os.path.exists(txt): continue
    png = os.path.join(out, '_page.png')
    d[i].get_pixmap(dpi=300).save(png)
    subprocess.run([TESS, png, txt[:-4], '-l', 'eng', '--psm', '3'], env=env, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if i % 20 == 0: print('page', i, flush=True)
print('DONE', pdf)
