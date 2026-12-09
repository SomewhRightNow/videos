# Bird's-eye flyovers from real satellite imagery (Esri World Imagery) using the shared _engine globe/tile code.
# python3 logs/sat.py fetch | <key> ...   -> assets/prep/clips/<key>/f_%05d.jpg (24 fps, 1920x1080)
import os, sys, math, json
os.environ.setdefault('ENGINE_SIZE', '1920x1080')
sys.path.insert(0, '/home/user/Filmler/_engine')
import engine as E
from PIL import Image, ImageDraw, ImageFont
import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
E.ENG = os.path.join(HERE, 'assets', 'sat')          # tiles/ and world/ live here
os.makedirs(E.ENG, exist_ok=True)
os.chdir(E.ENG)
E.COLS, E.ROWS = 14, 10
W, H = E.W, E.H
MONO = '/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'
BIG = os.path.join(HERE, 'fonts', 'cond.ttf')
GOLD = (238, 188, 72); WHITE = (255, 255, 255)
FPS = 24

T = {   # key: lat, lon, zmin, zmax, start globe (lat, lon), seconds, labels [(text, zfrom, zto, lat, lon, gold)]
    'sat_london': dict(lat=51.5142, lon=-0.0886, z1=16.6, start=(28, -38), secs=5.6, glob=1.5,
                       labels=[('LONDON', 7.6, 12.8, 51.507, -0.128, False),
                               ('BANK OF ENGLAND · THREADNEEDLE ST.', 14.6, 99, 51.5142, -0.0886, True)]),
    'sat_washington': dict(lat=38.8899, lon=-77.0091, z1=16.2, start=(18, -20), secs=6.0, glob=1.6,
                           labels=[('WASHINGTON, D.C.', 7.6, 12.6, 38.9072, -77.0369, False),
                                   ('U.S. CAPITOL', 14.2, 99, 38.8899, -77.0091, True)]),
    'sat_berlin': dict(lat=52.5146, lon=13.4006, z1=16.4, start=(30, -10), secs=6.8, glob=1.6,
                       labels=[('BERLIN', 7.6, 12.6, 52.52, 13.405, False),
                               ('FORMER REICHSBANK', 14.4, 99, 52.5146, 13.4006, True)]),
}


def fetch():
    jobs = []
    for z, n in ((4, 16), (5, 32)):
        for x in range(n):
            for y in range(n):
                p = f'{E.ENG}/tiles/{z}/{x}_{y}.jpg'
                if not os.path.exists(p):
                    jobs.append((f'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', p))
    tg = {k: (v['lat'], v['lon'], 3, 18) for k, v in T.items()}
    jobs += E.tile_jobs(tg)
    for z in range(0, 20):
        os.makedirs(f'{E.ENG}/tiles/{z}', exist_ok=True)
    print('tiles to fetch', len(jobs), flush=True)
    import subprocess
    lst = '\n'.join(f'{u} {p}' for u, p in jobs)
    subprocess.run("xargs -P 12 -n 2 sh -c 'curl -s -m 30 --retry 3 -o \"$1\" \"$0\"'", shell=True, input=lst.encode())
    os.makedirs(f'{E.ENG}/world', exist_ok=True)
    for z, n in ((4, 16), (5, 32)):
        im = Image.new('RGB', (n * 256, n * 256))
        for x in range(n):
            for y in range(n):
                try: im.paste(Image.open(f'{E.ENG}/tiles/{z}/{x}_{y}.jpg'), (x * 256, y * 256))
                except Exception: pass
        im.save(f'{E.ENG}/world/world{z}.jpg', quality=92)
    E.build_mosaics(tg)


def font(p, s):
    return ImageFont.truetype(p, s)


def text_shadow(img, xy, txt, f, fill, anchor='ms', a=1.0):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x, y = xy
    for dx, dy in ((0, 4), (3, 3), (-3, 3)):
        d.text((x + dx, y + dy), txt, font=f, fill=(0, 0, 0, int(170 * a)), anchor=anchor)
    d.text((x, y), txt, font=f, fill=fill + (int(255 * a),), anchor=anchor)
    img.alpha_composite(lay)


def hud(img, z, lat, lon):
    d = ImageDraw.Draw(img); f = font(MONO, 34)
    view_km = 40075 * math.cos(math.radians(lat)) / (256 * 2 ** z) * H
    alt = f'{view_km:,.1f} KM' if view_km < 100 else f'{view_km:,.0f} KM'
    d.text((48, 44), f'{abs(lat):.4f}° {"N" if lat >= 0 else "S"}   {abs(lon):.4f}° {"E" if lon >= 0 else "W"}', font=f, fill=(255, 255, 255, 225))
    d.text((48, 90), f'VIEW  {alt}', font=f, fill=GOLD + (235,))


def credit(img):
    d = ImageDraw.Draw(img)
    d.text((W - 20, H - 30), 'Imagery: Esri, Maxar, Earthstar Geographics', font=font(MONO, 18), fill=(255, 255, 255, 150), anchor='ra')


def clip(key):
    c = T[key]; lat, lon = c['lat'], c['lon']
    out = f'{HERE}/assets/prep/clips/{key}'; os.makedirs(out, exist_ok=True)
    n = int(c['secs'] * FPS); tg = c['glob']
    R0, R1 = 330, 1350
    zh = math.log2(R1 * 2 * math.pi * math.cos(math.radians(lat)) / 256)   # globe radius == map scale here
    zoom_end = c['secs'] - 0.7
    for i in range(n):
        t = i / FPS
        fp = f'{out}/f_{i + 1:05d}.jpg'
        if os.path.exists(fp): continue
        if t < tg:
            p = E.ease_io(t / tg)
            la = E.lerp(c['start'][0], lat, p); lo = E.lerp(c['start'][1], lon, p)
            R = R0 * (R1 / R0) ** (p ** 1.2)
            img = E.render_globe(la, lo, R).convert('RGBA')
            hud(img, math.log2(R * 2 * math.pi * math.cos(math.radians(la)) / 256), la, lo)
        else:
            p = E.prog(t, tg, zoom_end)
            z = E.lerp(zh, c['z1'], E.ease_io(p) ** 0.9)
            rot = -3 * p
            img = E.render_map(lat, lon, z, rot).convert('RGBA')
            dz = 0.04 * (c['z1'] - zh) / max(0.5, zoom_end - tg) * (1 - abs(2 * p - 1))
            if 0 < p < 1:
                img = E.zoom_blur(img.convert('RGB'), min(0.016, dz * 0.12)).convert('RGBA')
            S = lambda a, b: E.geo2screen(a, b, lat, lon, z, rot)
            for txt, za, zb, la2, lo2, gold in c['labels']:
                a = E.clamp((z - za) / 0.8) * (E.clamp((zb - z) / 0.8) if zb < 90 else 1)
                if a <= 0: continue
                x, y = S(la2, lo2)
                d = ImageDraw.Draw(img)
                d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(GOLD if gold else WHITE) + (int(255 * a),))
                if gold:
                    ph = (t * 0.7) % 1.0; r = 20 + ph * 140
                    d.ellipse([x - r, y - r, x + r, y + r], outline=GOLD + (int(200 * (1 - ph) * a),), width=4)
                text_shadow(img, (x, y - 40), txt, font(BIG, 86 if not gold else 64), GOLD if gold else WHITE, a=a)
            hud(img, z, lat, lon)
            if t < tg + 0.4:   # dissolve from globe
                q = (t - tg) / 0.4
                pg = 1.0
                g = E.render_globe(lat, lon, R1).convert('RGBA')
                img = Image.blend(g, img, E.ease_io(q))
        credit(img)
        img.convert('RGB').save(fp, quality=90)
    print(key, n, 'frames', flush=True)


def spin(key='sat_globe', secs=5.0):
    out = f'{HERE}/assets/prep/clips/{key}'; os.makedirs(out, exist_ok=True)
    n = int(secs * FPS)
    for i in range(n):
        fp = f'{out}/f_{i + 1:05d}.jpg'
        if os.path.exists(fp): continue
        t = i / FPS
        img = E.render_globe(18, 20 - 14 * t, 430 + 12 * t).convert('RGBA')
        credit(img); img.convert('RGB').save(fp, quality=90)
    print(key, n, 'frames', flush=True)


if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a == 'fetch': fetch()
        elif a == 'sat_globe': spin()
        else: clip(a)
