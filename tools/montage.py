"""tools/montage.py <outdir> [per_sheet=4] – joins the PNGs of phone-shots.mjs into contact sheets sheet-N.png
(pages side by side with the page path above each one)."""
import sys, os, glob
from PIL import Image, ImageDraw
out = sys.argv[1]; per = int(sys.argv[2]) if len(sys.argv) > 2 else 4
names = {}
lp = os.path.join(out, 'list.txt')
if os.path.exists(lp):
    for ln in open(lp, encoding='utf-8'):
        k, _, rest = ln.strip().partition(' ')
        names[k] = rest
files = sorted(f for f in glob.glob(os.path.join(out, '[0-9][0-9].png')))
for i in range(0, len(files), per):
    ims = [Image.open(f).convert('RGB') for f in files[i:i + per]]
    cap = 34
    w = sum(im.width for im in ims) + 10 * (len(ims) - 1); h = max(im.height for im in ims) + cap
    sheet = Image.new('RGB', (w, h), (120, 120, 120)); d = ImageDraw.Draw(sheet); x = 0
    for f, im in zip(files[i:i + per], ims):
        k = os.path.basename(f)[:2]
        d.text((x + 4, 4), names.get(k, k)[:60], fill=(255, 255, 255))
        d.text((x + 4, 18), names.get(k, k)[60:120], fill=(255, 255, 255))
        sheet.paste(im, (x, cap)); x += im.width + 10
    sheet.save(os.path.join(out, f'sheet-{i // per + 1}.png'))
print(len(files), 'pages ->', (len(files) + per - 1) // per, 'sheets')
