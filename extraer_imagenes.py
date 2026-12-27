#!/usr/bin/env python3
"""Extrae las figuras de un PDF cuyas paginas son imagenes escaneadas.

Con catalogo (recortes y nombres exactos):
  python3 extraer_imagenes.py U5.pdf -c catalogo_U5.txt -o imagenes_U5 --pagina-libro 110
Automatico (detecta figuras y propone nombre con el texto cercano):
  python3 extraer_imagenes.py U6.pdf -o imagenes_U6
El modo automatico escribe tambien catalogo.txt: corrige ahi nombres o
recuadros y vuelve a ejecutar con -c catalogo.txt.

Cada linea del catalogo: pagina|x0,y0,x1,y1|nombre  y, opcional, un cuarto campo
|x0,y0,x1,y1;... con zonas que se pintan de blanco (texto vecino que se cuela).

--pagina-libro N : numero impreso de la primera pagina (para el prefijo pNNN)
--fuente / --desde : recortar de otro PDF con mas calidad, empezando en esa pagina
"""
import argparse, io, os, re, unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
os.environ.setdefault("OMP_THREAD_LIMIT", "1")  # Tesseract: un hilo por proceso
import numpy as np
import pymupdf
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

BASE = (1736, 2151)          # tamano de referencia de las coordenadas
VACIAS = set("""de la el los las un una y o en con por para que del al se su sus es son
a e lo como si no mas cual cuando desde este esta""".split())


def pagina(pdf, n):
    """Imagen de la pagina n (1..) sin recomprimir."""
    with pymupdf.open(pdf) as d:
        p = d[n - 1]
        ims = p.get_images()
        if len(ims) == 1:
            im = Image.open(io.BytesIO(d.extract_image(ims[0][0])["image"]))
        else:
            px = p.get_pixmap(dpi=96)
            im = Image.frombytes("RGB", (px.width, px.height), px.samples)
        return im.convert("RGB")


def limpia(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^\w-]+", "_", s).strip("_")


def detectar(args):
    """Devuelve [(pagina, caja, nombre)] de una pagina."""
    import pytesseract
    pdf, n = args
    im = pagina(pdf, n).resize(BASE)
    a = np.asarray(im).astype(int)
    t = pytesseract.image_to_data(im, lang="spa", config="--psm 3",
                                  output_type=pytesseract.Output.DICT)
    pal = [(t["left"][i], t["top"][i], t["width"][i], t["height"][i], t["text"][i],
            (t["block_num"][i], t["par_num"][i], t["line_num"][i]))
           for i in range(len(t["text"]))
           if float(t["conf"][i]) > 40 and re.search(r"[^\W\d_]{2}", t["text"][i])
           and t["height"][i] < 90]
    tinta = (a.min(axis=2) < 238)
    if tinta.mean() > .6:       # pagina con foto de fondo: entera
        return [(n, (0, 0) + BASE, "pagina_con_fondo")]
    lineas = {}
    for x, y, w, h, s, k in pal:
        lineas.setdefault(k, []).append((x, y, w, h, s))
    texto = np.zeros(tinta.shape, bool)
    for ws in lineas.values():  # solo se borran lineas de 3+ palabras
        if len(ws) >= 3:
            x0 = min(w[0] for w in ws); x1 = max(w[0] + w[2] for w in ws)
            y0 = min(w[1] for w in ws); y1 = max(w[1] + w[3] for w in ws)
            if np.median(a[y0:y1, x0:x1].min(axis=2)) < 215:
                continue        # "texto" leido dentro de una foto
            texto[max(0, y0 - 5):y1 + 6, max(0, x0 - 45):x1 + 6] = True
    m = tinta & ~texto
    m[:, :70] = m[:, 1665:] = m[:40] = m[2030:] = False
    lab, _ = ndi.label(m)       # fuera filetes horizontales
    for i, s in enumerate(ndi.find_objects(lab), 1):
        if s[0].stop - s[0].start < 9 and s[1].stop - s[1].start > 100:
            m[s] &= lab[s] != i
    lab, _ = ndi.label(ndi.binary_dilation(m, iterations=9))
    res = []
    for i, s in enumerate(ndi.find_objects(lab), 1):
        ys, xs = np.nonzero(m[s] & (lab[s] == i))
        if not len(ys):
            continue
        y0, y1 = s[0].start + ys.min(), s[0].start + ys.max() + 1
        x0, x1 = s[1].start + xs.min(), s[1].start + xs.max() + 1
        w, h = x1 - x0, y1 - y0
        cub = texto[y0:y1, x0:x1].mean()
        if min(w, h) < 95 or w * h < 14000 or cub > .3:
            continue
        # nombre: linea de texto mas cercana con palabras utiles
        mejor = (1e9, "")
        for ws in lineas.values():
            util = [limpia(q[4]).lower() for q in ws]
            util = [u for u in util if len(u) > 2 and u not in VACIAS]
            if len(util) < 2:
                continue
            lx0 = min(q[0] for q in ws); lx1 = max(q[0] + q[2] for q in ws)
            ly = ws[0][1]
            dx = max(lx0 - x1, x0 - lx1, 0); dy = max(y0 - ly, ly - y1, 0)
            mejor = min(mejor, (dx + dy, "_".join(util[:5])))
        res.append((n, (max(0, x0 - 6), max(0, y0 - 6), x1 + 6, y1 + 6),
                    mejor[1] or "figura"))
    # quitar recuadros contenidos en otro
    return [r for r in res if not any(
        r is not q and q[1][0] <= r[1][0] and q[1][1] <= r[1][1]
        and q[1][2] >= r[1][2] and q[1][3] >= r[1][3] for q in res)]


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("-o", "--salida", default="imagenes")
    ap.add_argument("-c", "--catalogo")
    ap.add_argument("--pagina-libro", type=int, default=1)
    ap.add_argument("--fuente")
    ap.add_argument("--desde", type=int, default=1)
    o = ap.parse_args()
    out = Path(o.salida); out.mkdir(parents=True, exist_ok=True)
    if o.catalogo:
        figs = []
        for l in Path(o.catalogo).read_text(encoding="utf-8").splitlines():
            if l.strip() and not l.startswith("#"):
                p, c, nom, *tapar = l.split("|")
                figs.append((int(p), tuple(map(int, c.split(","))), nom.strip(),
                             [tuple(map(int, z.split(","))) for z in tapar[0].split(";")]
                             if tapar else []))
    else:
        with pymupdf.open(o.pdf) as d:
            total = len(d)
        with ProcessPoolExecutor() as ex:
            figs = [f for r in ex.map(detectar, [(o.pdf, i + 1) for i in range(total)])
                    for f in r]
        (out / "catalogo.txt").write_text(
            "# pagina_pdf | x0,y0,x1,y1 (sobre pagina de 1736x2151) | nombre\n" +
            "".join(f"{p}|{','.join(str(int(v)) for v in c)}|{nom}\n" for p, c, nom in figs),
            encoding="utf-8")
    usados, ant, im = {}, None, None
    for p, c, nom, *tapar in figs:
        if p != ant:
            im = pagina(o.fuente, p + o.desde - 1) if o.fuente else pagina(o.pdf, p)
            ant = p
        fx, fy = im.width / BASE[0], im.height / BASE[1]
        base = f"p{p + o.pagina_libro - 1:03d}_{limpia(nom)}"
        usados[base] = usados.get(base, 0) + 1
        if usados[base] > 1:
            base += f"_{usados[base]}"
        rec = im.crop((round(c[0] * fx), round(c[1] * fy),
                       min(im.width, round(c[2] * fx)), min(im.height, round(c[3] * fy))))
        for x0, y0, x1, y1 in (tapar[0] if tapar else []):
            ImageDraw.Draw(rec).rectangle(
                (round((x0 - c[0]) * fx), round((y0 - c[1]) * fy),
                 round((x1 - c[0]) * fx), round((y1 - c[1]) * fy)),
                fill="white" if rec.mode != "L" else 255)
        rec.save(out / f"{base}.png", optimize=True)
    print(f"{len(figs)} imagenes en {out}/")


if __name__ == "__main__":
    main()
