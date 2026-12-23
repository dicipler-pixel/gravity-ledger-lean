from pathlib import Path
import collections, hashlib, json, re, subprocess, unicodedata
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path('/workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo')
OUT = ROOT / '.scratch/synthesis-integration/final-candidate/visual'
OUT.mkdir(parents=True, exist_ok=True)
PDF = {
    'frozen-simplified': ROOT / 'results/zero-citation/single-paper.pdf',
    'frozen-expanded': ROOT / 'results/zero-citation/single-paper-expanded.pdf',
    'candidate-simplified': ROOT / '.scratch/synthesis-integration/final-candidate/pdf/single-paper.pdf',
    'candidate-expanded': ROOT / '.scratch/synthesis-integration/final-candidate/pdf/single-paper-expanded.pdf',
}

def run(args, **kw):
    return subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True, **kw).stdout

def norm(s):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFKC', s)).strip()

def layout_pages(path):
    pages = path.read_text().split('\f')
    if pages and not pages[-1].strip(): pages.pop()
    return pages

def body_text(s):
    lines = s.splitlines()
    for i in range(len(lines)-1, -1, -1):
        if lines[i].strip():
            if re.fullmatch(r'\d+', lines[i].strip()): lines.pop(i)
            break
    return norm('\n'.join(lines))

summary = {'pdfs': {}, 'maps': {}, 'anchors': {}}
texts = {}
for name, pdf in PDF.items():
    dest = OUT / name
    dest.mkdir(exist_ok=True)
    run(['pdftotext', '-layout', str(pdf), str(dest / 'layout.txt')])
    run(['pdftotext', '-bbox-layout', str(pdf), str(dest / 'bbox.html')])
    run(['pdftoppm', '-r', '120', '-png', str(pdf), str(dest / 'page')])
    rasters = sorted(dest.glob('page-*.png'))
    pages = layout_pages(dest / 'layout.txt')
    texts[name] = pages
    root = ET.parse(dest / 'bbox.html').getroot()
    xml_pages = root.findall('.//{*}page')
    over = []
    maxima = []
    unicode_bad = []
    for i, page in enumerate(xml_pages, 1):
        words = page.findall('.//{*}word')
        x_max = max((float(w.attrib['xMax']) for w in words), default=0.0)
        maxima.append(x_max)
        if x_max > 545:
            over.append({'page': i, 'xMax': x_max, 'text': ' '.join((w.text or '') for w in words if float(w.attrib['xMax']) > 545)})
        text = '\n'.join((w.text or '') for w in words)
        if '\ufffd' in text or '\x00' in text: unicode_bad.append(i)
    edge_pages = []
    ink_bounds = []
    for i, raster in enumerate(rasters, 1):
        a = np.asarray(Image.open(raster).convert('L'))
        ys, xs = np.where(a < 245)
        if len(xs) == 0:
            ink_bounds.append(None)
            edge_pages.append({'page': i, 'reason': 'blank'})
            continue
        ink_bounds.append([int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())])
        h, w = a.shape
        if (a[:2, :] < 245).any() or (a[-2:, :] < 245).any() or (a[:, :2] < 245).any() or (a[:, -2:] < 245).any():
            edge_pages.append({'page': i, 'reason': 'physical-edge ink'})
    info = run(['pdfinfo', str(pdf)])
    fonts = run(['pdffonts', str(pdf)])
    (dest / 'pdfinfo.txt').write_text(info)
    (dest / 'fonts.txt').write_text(fonts)
    summary['pdfs'][name] = {
        'sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
        'pages': len(pages), 'rasters': len(rasters), 'xml_pages': len(xml_pages),
        'over_545pt': over, 'max_word_x_pt': max(maxima, default=0),
        'physical_edge_pages': edge_pages, 'unicode_bad_pages': unicode_bad,
        'font_rows': max(0, len(fonts.splitlines()) - 2),
        'ink_bounds_px_at_120dpi': ink_bounds,
    }
    assert len(pages) == len(rasters) == len(xml_pages)

# Exact normalized text mapping and, for exact counterparts, raster comparison excluding footer.
for edition in ['simplified', 'expanded']:
    frozen = texts['frozen-' + edition]
    candidate = texts['candidate-' + edition]
    index = collections.defaultdict(list)
    for j, page in enumerate(frozen, 1): index[body_text(page)].append(j)
    rows = []
    for i, page in enumerate(candidate, 1):
        exact = index.get(body_text(page), [])
        rows.append({'candidate': i, 'frozen_exact': exact})
    summary['maps'][edition] = rows
    frozen_dir = OUT / ('frozen-' + edition)
    candidate_dir = OUT / ('candidate-' + edition)
    def numbered(directory, i):
        return next(directory.glob(f'page-{i:02d}.png' if directory == next(directory.parent.glob('frozen-simplified')) else f'page-{i:03d}.png'), None)
    # Use actual zero-padding discovered from files rather than assumptions.
    f_files = {int(re.search(r'(\d+)$', p.stem).group(1)): p for p in frozen_dir.glob('page-*.png')}
    c_files = {int(re.search(r'(\d+)$', p.stem).group(1)): p for p in candidate_dir.glob('page-*.png')}
    pixel_matches = []
    for row in rows:
        if len(row['frozen_exact']) != 1: continue
        j = row['frozen_exact'][0]
        a = Image.open(c_files[row['candidate']]).convert('RGB')
        b = Image.open(f_files[j]).convert('RGB')
        if a.size != b.size: continue
        aa = np.asarray(a)[:-60]
        bb = np.asarray(b)[:-60]
        row['different_rgb_pixels_excluding_footer'] = int(np.any(aa != bb, axis=2).sum())
        if row['different_rgb_pixels_excluding_footer'] == 0: pixel_matches.append([row['candidate'], j])
    summary['maps'][edition + '_pixel_identical_excluding_footer'] = pixel_matches

# Contact sheets for every candidate page.
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
except OSError: font = ImageFont.load_default()
for edition in ['simplified', 'expanded']:
    directory = OUT / ('candidate-' + edition)
    files = {int(re.search(r'(\d+)$', p.stem).group(1)): p for p in directory.glob('page-*.png')}
    sheet_dir = OUT / ('contact-' + edition)
    sheet_dir.mkdir(exist_ok=True)
    count = len(files)
    for first in range(1, count + 1, 16):
        last = min(count, first + 15)
        sheet = Image.new('RGB', (4 * 255, 4 * 352), '#d0d0d0')
        draw = ImageDraw.Draw(sheet)
        for k, p in enumerate(range(first, last + 1)):
            x, y = (k % 4) * 255, (k // 4) * 352
            im = Image.open(files[p]).convert('RGB'); im.thumbnail((255, 330), Image.Resampling.LANCZOS)
            draw.text((x + 5, y + 2), f'{edition} page {p}', fill='black', font=font)
            sheet.paste(im, (x, y + 22))
        sheet.save(sheet_dir / f'pages-{first:03d}-{last:03d}.png')

anchors = {
    'Lebesgue integrable': 'Lebesgue integrable',
    'nonempty selection': 'nonempty',
    'transported logarithm': 'transported logarithm',
    'nilpotent traceless': 'traceless without triangularization',
    'full-spectrum records': 'For full-spectrum records',
    'response implementation': 'RESPONSE-IMPLEMENTATION',
    'model-theoretic scope': 'model-theoretic independence theorem',
    'screen comparison': 'function-to-function comparison',
    'citation-free subtitle': 'citation-free derivation with explicit mathematical and physical premises',
}
for edition in ['simplified', 'expanded']:
    found = {}
    pages = texts['candidate-' + edition]
    for label, needle in anchors.items():
        found[label] = [i for i, page in enumerate(pages, 1) if norm(needle) in norm(page)]
    summary['anchors'][edition] = found

(OUT / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps({
    'pdfs': summary['pdfs'],
    'map_counts': {k: {'exact': sum(bool(r['frozen_exact']) for r in v), 'pixel_identical': len(summary['maps'].get(k + '_pixel_identical_excluding_footer', []))} for k, v in summary['maps'].items() if isinstance(v, list) and k in ['simplified', 'expanded']},
    'anchors': summary['anchors'],
}, indent=2))
