"""TCG PIRIREIS (S-330, Reis sinifi) denizaltisi - 1:350 basilabilir maket.
Olculer: boy 68.35 m, cap 6.3 m, omurgadan yelken ustune 13.1 m (yayinlanan). Diger her sey fotograftan.
Govde koordinatlari metre: u burundan kica, y iskele +, z basincli govde ekseni 0. Model mm, burun +X.

Kullanim: python pirireis.py <klasor>
"""
import json, math, os, struct, sys
import numpy as np
from manifold3d import Manifold, Mesh, CrossSection, OpType, JoinType
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties

K = 1000 / 350          # 1 m = K mm
LOA = 68.35
CL = 0.13               # gecme boslugu (her yanda)
CH = 0.35               # agiz pahi
U1, U2 = 36.0, 58.0     # govde ek yerleri
UE = 66.2               # tekne kesitlerinin sonu
UK = 66.9               # kic konisinin sonu, pervane gobegi buradan baslar
DECK = 4.75             # duz guverte
KEEL = -3.15
FONT_FILE = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "arialbd.ttf")


def X(u):
    return (LOA / 2 - u) * K


def Z(z):
    return z * K


def union(ms):
    return Manifold.batch_boolean(list(ms), OpType.Add)


def hull(pts):
    return Manifold.hull_points(np.asarray(pts, float))


def box(u0, u1, y0, y1, z0, z1):
    """Metre kutu."""
    return hull([[X(u), y * K, z * K] for u in (u0, u1) for y in (y0, y1) for z in (z0, z1)])


def mbox(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def poly(pts):
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])


def side(pts, y0=-30.0, y1=30.0):
    """(u, z) metre konturunu y boyunca uzat (mm)."""
    c = poly([(X(u), Z(z)) for u, z in pts])
    return c.extrude(y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])


def plan(pts, z0, z1):
    """(u, y) metre konturunu z0..z1 (mm) arasinda uzat."""
    return poly([(X(u), y * K) for u, y in pts]).extrude(z1 - z0).translate([0, 0, z0])


def cylx(x0, x1, y, z, r, seg=24):
    return Manifold.cylinder(x1 - x0, r, r, seg).rotate([0, 90, 0]).translate([x0, y, z])


def cylz(u, y, z0, z1, r0, r1=None, seg=24):
    """z0, z1, r mm."""
    return Manifold.cylinder(z1 - z0, r0, r0 if r1 is None else r1, seg).translate([X(u), y, z0])


def merge(m):
    """Hacimsiz kirintilari at."""
    hepsi = m.decompose()
    p = [q for q in hepsi if abs(q.volume()) > 0.02]
    if len(p) == len(hepsi):
        return m
    return p[0] if len(p) == 1 else union(p)


# ------------------------------------------------------------ govde
#      u     alt    ust   yari en
KESIT = [(0.00, 0.20, 0.90, 0.30), (0.05, -0.30, 1.55, 0.82), (0.15, -0.80, 2.10, 1.27), (0.35, -1.32, 2.68, 1.72),
         (0.80, -1.85, 3.30, 2.15), (1.7, -2.45, 4.00, 2.60),
         (3.0, -2.82, 4.42, 2.90), (5.0, -3.07, 4.68, 3.08), (9.0, -3.15, 4.75, 3.15), (46.0, -3.15, 4.75, 3.15),
         (50.0, -3.00, 4.62, 3.00), (54.0, -2.55, 4.30, 2.56), (58.0, -1.95, 3.75, 1.98), (61.0, -1.38, 2.95, 1.40),
         (63.5, -0.98, 1.90, 1.00), (UE, -0.72, 0.75, 0.72)]
KU = np.array(KESIT).T


def pchip(x, y, xs):
    """Tasma yapmayan kubik ara deger."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    h = np.diff(x)
    d = np.diff(y) / h
    m = np.zeros_like(y)
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    m[0], m[-1] = d[0], d[-1]
    i = np.clip(np.searchsorted(x, xs, side="right") - 1, 0, len(x) - 2)
    t = (xs - x[i]) / h[i]
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * y[i] + (t ** 3 - 2 * t ** 2 + t) * h[i] * m[i]
            + (-2 * t ** 3 + 3 * t ** 2) * y[i + 1] + (t ** 3 - t ** 2) * h[i] * m[i + 1])


def stations():
    bas = [0, .02, .05, .1, .15, .23, .35, .47, .62, .8, 1.0, 1.2, 1.45, 1.7, 2.0, 2.35, 2.7, 3.0, 3.5, 4.0, 4.5, 5.0,
           5.7, 6.5, 7.5, 9, 10.5, 12]
    return bas + [float(u) for u in np.arange(46, UE - 0.3, 0.6)] + [UE]


def section(u, d=0.0):
    """u kesitindeki dis bukey kontur (y, z), metre. d > 0 iceri."""
    zb, zt, hw = (float(pchip(KU[0], KU[i], u)) for i in (1, 2, 3))
    zb, zt, hw = zb + d, zt - d, max(hw - d, 0.08)
    t = np.linspace(0, 2 * np.pi, 128, endpoint=False)
    pts = [(hw * np.cos(a), np.sin(a) * (min(hw, zt) if np.sin(a) > 0 else -zb)) for a in t]
    for s in (1, -1):                                       # ust bina (casing)
        a, b, c = (float(np.interp(u, [2.0, 12.0], v)) for v in ((0.92, 0.76), (0.84, 0.62), (0.66, 0.48)))   # basta dolgun
        ek = [(s * hw * a, zt - 1.75), (s * hw * b, zt - 0.40), (s * hw * c, zt)]
        pts += [p for p in ek if u > 1 or p[1] >= zb]   # burun ucunda govde altina sarkan yaprak olmasin
    # omuzlari yuvarlat
    r = min(0.9, 0.42 * hw, 0.3 * (zt - zb))
    cs = CrossSection.hull_points(np.array(pts)).offset(-r, JoinType.Round, 2.0, 96).offset(r, JoinType.Round, 2.0, 96)
    return cs.to_polygons()[0]


def loft(d=0.0, u0=0.0, u1=UE):
    u0 = max(u0, d)                                         # ic govde burunda da d kadar geride
    us = [u for u in stations() if u0 + 1e-3 < u < u1]
    us = [u0] + us + [u1]
    rings = [[[X(u), y * K, z * K] for y, z in section(u, d)] for u in us]
    return union(hull(a + b) for a, b in zip(rings, rings[1:]))


def kuyruk():
    """Son kesitten pervane gobegine kadar koni ucu."""
    son = section(UE)
    return hull([[X(u), y * K * k, z * K * k] for u, k in ((UE, 1.0), (UK, 0.97)) for y, z in son])


def half_width(u, z):
    """z yuksekliginde govdenin yari eni (metre)."""
    hs = section(u)
    ys = []
    for a, b in zip(hs, np.roll(hs, -1, axis=0)):
        if (a[1] - z) * (b[1] - z) <= 0 and a[1] != b[1]:
            ys.append(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]))
    return max(ys)


# ------------------------------------------------------------ gecme
def yz(pts):
    """(y, z) mm konturu."""
    return poly(pts)


def px(c, x0, x1):
    """(y, z) kesitini X boyunca uzat."""
    return c.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def grow(c, d):
    return c.offset(d, JoinType.Miter, 4.0) if d else c


def pinx(c, x0, x1):
    """Iki ucu pahli, X boyunca pim."""
    def s(cc, x):
        return px(cc, x, x + 0.01)
    k = grow(c, -CH)
    return union([Manifold.batch_hull([s(k, x0), s(c, x0 + CH)]), px(c, x0 + CH - 0.005, x1 - CH + 0.005),
                  Manifold.batch_hull([s(c, x1 - CH - 0.01), s(k, x1 - 0.01)])])


def socketx(c, x, depth, d):
    """x yuzunden d yonune (+1/-1) giren, agzi pahli yuva."""
    big = grow(c, CL)
    lo, hi = sorted([x - d * 0.05, x + d * depth])
    mouth = Manifold.batch_hull([px(grow(big, CH), x - 0.005, x + 0.005),
                                 px(big, x + d * CH - 0.005, x + d * CH + 0.005)])
    return px(big, lo, hi) + mouth


# kama: ustu genis yamuk, ters takilamaz
KAMA = yz([(-3.2, -3.0), (3.2, -3.0), (4.4, 2.6), (-4.4, 2.6)])
KAMA_L = 5.0
# kic konisi pimi
PIM = yz([(-2.0, -1.0), (2.0, -1.0), (2.9, 2.9), (-2.9, 2.9)])
PIM_L = 4.0
# pervane pimi (kare, kirik koseli)
PPIM = yz([(-0.8, -0.8), (0.8, -0.8), (0.8, 0.35), (0.35, 0.8), (-0.8, 0.8)])
PPIM_L = 2.8

SP1 = (14.0, 3.0, 3.0)      # stand pimleri: u, boy (X), en (Y)
SP2 = (45.0, 5.0, 2.4)
SP_H, SP_DEEP = 2.0, 2.4

# ------------------------------------------------------------ yelken ve dumenler
# (u, yari en)
YAYAK = [(24.5, .14), (25.2, .58), (26.5, 1.00), (28.3, 1.27), (31.0, 1.36), (35.0, 1.30), (37.4, 1.04), (39.4, .55)]
YP = YAYAK + [(u, -y) for u, y in YAYAK[::-1]]
GOMME = 2.0                 # yelken guverteye gomulme, mm
# (u, guverteden yukseklik)
YPROFIL = [(24.5, -1), (24.5, 0), (25.2, .12), (25.8, .4), (26.35, .85), (26.8, 1.35), (27.2, 2.0), (27.55, 2.7), (27.85, 3.45),
           (28.1, 4.1), (28.35, 4.6), (28.65, 4.93), (29.0, 5.12), (29.5, 5.2),
           (38.9, 5.2), (39.02, 5.05), (39.4, 0), (39.4, -1)]
MASTLAR = [(32.2, 8.0, 0.50), (33.5, 14.2, 0.66), (35.4, 10.4, 1.25), (37.1, 5.0, 0.55)]   # u, boy mm, yaricap mm

DZ, DT = 2.9, 1.2           # bas dumen ekseni (m), kalinlik (mm)
DU0, DU1 = 14.5, 16.8
DTAB = 2.4                  # govdeye giren kisim, mm


def bas_dumen(s):
    """Monte konumda bas dumen; s +1 iskele."""
    w = half_width((DU0 + DU1) / 2, DZ)
    ic = w - DTAB / K
    pts = [(DU0, ic), (DU1, ic), (DU1, w + .1), (DU1 - .25, 3.75), (DU1 - .55, 4.0), (DU0 + .55, 4.0),
           (DU0 + .25, 3.75), (DU0, w + .1)]
    return plan([(u, s * y) for u, y in pts], Z(DZ) - DT / 2, Z(DZ) + DT / 2)


def bas_dumen_yuvasi(s):
    w = half_width((DU0 + DU1) / 2, DZ)
    ic = (w - DTAB / K) * K - CL
    y0, y1 = sorted([s * ic, s * (w * K + 2.0)])
    return mbox(X(DU1) - CL, X(DU0) + CL, y0, y1, Z(DZ) - DT / 2 - CL, Z(DZ) + DT / 2 + CL)


def dumen_agzi_bolgesi(s, pay=0.0):
    """Yuva ustunde 1 mm derinlige kadar acilan bolge; duz yuzle, ince dudak kalmasin."""
    yd = half_width((DU0 + DU1) / 2, DZ) * K - 1.0 - pay
    return mbox(X(17.3), X(14.1), *sorted([s * yd, s * (yd + 4)]), Z(DZ) + DT / 2 + CL - .001, Z(DECK))


def dumen_agzi():
    """Yalniz on govdeden cikar; govde() icinde yapilirsa arka yarinin ucgenleri de degisiyor."""
    kabuk = loft(-0.5 / K) - loft(0.40 / K)
    alt = kabuk ^ (box(14.1, 17.3, -5, 0, 2.43, 2.46) + box(14.1, 17.3, 0, 5, 2.43, 2.46))     # alt dudak 0,6
    return union([alt, dumen_agzi_bolgesi(1), dumen_agzi_bolgesi(-1)])


def dumen_agzi_boyasi():
    alt = box(14.1, 17.3, -5, 0, 2.43, 2.46) + box(14.1, 17.3, 0, 5, 2.43, 2.46)
    return "koyu", (loft(-0.5 / K) - loft(0.95 / K)) ^ union([alt, dumen_agzi_bolgesi(1, .1), dumen_agzi_bolgesi(-1, .1)])


def yelken_ayak(d, z0, z1):
    c = poly([(X(u), y * K) for u, y in YP])
    return grow(c, d).extrude(z1 - z0).translate([0, 0, z0])


KAPI = [(28.2, DECK + .15), (29.05, DECK + .15), (29.05, DECK + 1.75), (28.75, DECK + 1.95), (28.5, DECK + 1.95),
        (28.2, DECK + 1.75)]


def yelken():
    zd = Z(DECK)
    top = zd + Z(5.2)
    c = poly([(X(u), y * K) for u, y in YP])
    govde = c.extrude(top - zd + 0.02, 0, 0, (1.0, 0.80)).translate([0, 0, zd - 0.01])
    on = [(u, h) for u, h in YPROFIL if 24.5 <= u <= 29.5 and h >= 0][1:]           # on yuz egrisi
    hs = np.linspace(0, 5.2, 40)
    us = pchip([h for _, h in on], [u for u, _ in on], hs)
    pr = [(24.5, -1)] + [(float(u), float(h)) for u, h in zip(us, hs)] + [p for p in YPROFIL if p[0] > 29.5]
    govde ^= side([(u, DECK + h) for u, h in pr])
    y = govde + yelken_ayak(0, zd - GOMME, zd)
    boya = []
    y -= box(29.7, 31.3, -0.55, 0.55, (top - 1.6) / K, 12)                 # acik kopru cukuru
    for s in (1, -1):
        kabuk = govde.translate([0, s * 0.3, 0]) - govde.translate([0, -s * 0.45, 0])
        cam = union(kabuk ^ side([(u, DECK + 2.95), (u + .48, DECK + 2.95), (u + .48, DECK + 3.55), (u, DECK + 3.55)],
                                 *((0, 30) if s > 0 else (-30, 0))) for u in (28.3, 29.0))
        lamba = kabuk ^ side([(38.35, DECK + 4.35), (38.7, DECK + 4.35), (38.7, DECK + 4.75), (38.35, DECK + 4.75)],
                             *((0, 30) if s > 0 else (-30, 0)))
        kapi = kabuk ^ side(KAPI, *((0, 30) if s > 0 else (-30, 0)))
        ek = kabuk ^ box(36.3, 36.45, -5, 5, DECK + .1, DECK + 4.9)
        y -= union([cam, lamba, kapi, ek])
        dip = govde - govde.translate([0, -s * 1.0, 0])                   # pencere dipleri
        yan = (0, 30) if s > 0 else (-30, 0)
        camlar = side([(28.2, DECK + 2.9), (29.55, DECK + 2.9), (29.55, DECK + 3.6), (28.2, DECK + 3.6)], *yan)
        camlar += side([(38.3, DECK + 4.3), (38.75, DECK + 4.3), (38.75, DECK + 4.8), (38.3, DECK + 4.8)], *yan)
        cizgi = side(KAPI, *yan) + box(36.3, 36.45, *sorted([0, s * 5]), DECK + .1, DECK + 4.9)
        boya += [("koyu", dip ^ camlar), ("cizgi", dip ^ cizgi)]
    direk = []
    for u, h, r in MASTLAR:
        direk.append(cylz(u, 0, top - 0.3, top + h, r, r if r > 1 else max(0.5, r * 0.75)))
    u, h, r = MASTLAR[1]                                                   # periskop basi
    direk.append(cylz(u, 0, top + h - 4.6, top + h - 4.0, 0.62, 0.85) + cylz(u, 0, top + h - 4.0, top + h - 1.8, 0.85))
    u, h, r = MASTLAR[2]                                                   # kalin diregin bilezigi
    direk.append(cylz(u, 0, top + h - 1.6, top + h - 1.4, r, r + 0.2) + cylz(u, 0, top + h - 1.4, top + h, r + 0.2))
    direk = union(direk)
    boya.append(("koyu", direk))
    return merge(y + direk), boya


def fin(pts_uz=None, pts_uy=None, t=1.4):
    if pts_uz:
        return side(pts_uz, -t / 2, t / 2)
    return plan(pts_uy, -t / 2, t / 2)


def kic_dumenleri():
    ust = fin([(62.0, 0), (UK, 0), (UK, 4.8), (64.9, 4.8), (64.45, 4.55)])
    alt = fin([(62.2, 0), (UK, 0), (UK, -3.1), (64.7, -3.1), (64.0, -2.4)])
    yatay = union(fin(pts_uy=[(62.0, 0), (UK, 0), (UK, s * 4.3), (64.8, s * 4.3), (64.25, s * 3.9)], t=1.4)
                  for s in (1, -1))
    return union([ust, alt, yatay])


# ------------------------------------------------------------ govde ayrintilari
def govde():
    """Butun tekne (yelken, dumenler haric), kesimler ve boyalar."""
    g = loft()
    tasan = loft(-0.5 / K)                    # kabuklar yuzeyden tasar, sifir kalinlikli zar kalmasin
    s25, s40, s50 = (tasan - loft(d / K) for d in (0.25, 0.40, 0.55))
    kes, boya = [], []

    s90 = tasan - loft(0.95 / K)

    def oy(kabuk, bolge, renk="koyu"):
        kes.append(kabuk ^ bolge)
        if renk:
            pay = union(bolge.translate(v) for v in ((.04, 0, 0), (-.04, 0, 0), (0, 0, .04), (0, 0, -.04)))
            boya.append((renk, s90 ^ pay))              # oyugun dibi

    # borda boyunca ust bina ek seridi
    oy(s40, box(3.0, 57.0, -5, 5, 2.02, 2.25), None)
    boya.append(("koyu", s90 ^ box(3.0, 57.0, -5, 5, 1.95, 2.32)))
    # alt govdede sac ek yerleri
    for u in (5.2, 11.0, 17.5, 23.5, 29.5, 42.5, 48.5, 53.5):
        oy(s25, box(u, u + 0.16, -5, 5, -5, 2.02), None)
    # bas sonar kubbesi eki
    oy(s25, box(5.2, 5.36, -5, 5, 2.25, 6), None)
    # guverte: kaymaz yuruyus alani (cerceve oyma, ic koyu)
    for u0, u1, w in ((5.8, 23.4, 0.95), (40.4, 53.0, 0.90)):
        dis = [(u0, w - .2), (u0 + .4, w), (u1 - .4, w), (u1, w - .2), (u1, -w + .2), (u1 - .4, -w), (u0 + .4, -w), (u0, -w + .2)]
        c = poly([(X(u), y * K) for u, y in dis])
        cerceve = (c - grow(c, -0.45)).extrude(20).translate([0, 0, Z(3.5)])
        kes.append(s40 ^ cerceve)
        boya.append(("guverte", s40 ^ c.extrude(20).translate([0, 0, Z(3.5)])))
    # kapaklar: yuvarlak halka
    for u, y, r in ((8.0, 0, 0.55), (19.5, 0, 0.50), (43.0, 0, 0.50), (50.5, 0, 0.42)):
        halka = cylz(u, y * K, Z(3.5), Z(6), r * K, seg=40) - cylz(u, y * K, 0, Z(7), r * K - 0.45, seg=40)
        oy(s50, halka)
    # dikdortgen kapaklar
    for u0, u1, w in ((11.0, 13.4, .5), (21.5, 22.6, .4), (46.0, 47.6, .45)):
        c = poly([(X(u), y * K) for u, y in ((u0, w), (u1, w), (u1, -w), (u0, -w))])
        oy(s40, (c - grow(c, -0.45)).extrude(20).translate([0, 0, Z(3.5)]))
    for s in (1, -1):
        y0, y1 = (0, 5) if s > 0 else (-5, 0)
        # dortlu delik gruplari
        for u in (8.5, 20.0, 45.0, 51.5):
            for du in (0, .45):
                for dz in (0, .42):
                    oy(s50, box(u + du, u + du + .22, y0, y1, 2.55 + dz, 2.77 + dz))
        # su bosaltma agizlari
        for u, z in ((24.6, 1.45), (39.8, 1.45), (54.6, 1.35), (57.0, 1.45)):
            oy(s50, box(u, u + .7, y0, y1, z, z + .38))
        # seridin altinda dar suzme yariklari
        for u in np.arange(10.0, 52.0, 3.0):
            oy(s50, box(u, u + .55, y0, y1, 1.72, 1.90))
        oy(s40, box(14.1, 17.3, y0, y1, 2.45, 3.35))     # bas dumen yuvasinin cevresi
        # basta bordadaki kapak izi
        c = side([(4.0, .25), (5.0, .25), (5.0, 1.15), (4.0, 1.15)])
        ic = side([(4.18, .43), (4.82, .43), (4.82, .97), (4.18, .97)])
        oy(s25, (c - ic) ^ box(3, 6, y0, y1, -1, 3), None)
    # kic ust aciklik yariklari
    for s in (1, -1):
        oy(tasan - loft(1.0 / K), box(59.3, 61.3, *sorted([s * .16, s * .46]), 1.2, 6), "koyu")
    # bas yuzde yuvarlak agiz
    agiz = cylx(X(1.25), X(-1), 0, Z(2.75), 0.75)
    kes.append(agiz)
    boya.append(("koyu", agiz))
    # bas bodoslamada su cekimi isaretleri
    on40, on90 = (g.translate([0.5, 0, 0]) - g.translate([-t, 0, 0]) for t in (0.4, 0.9))     # bas yuzde eksen boyunca oyma
    for z in np.arange(-0.9, 2.2, 0.42):
        b = box(-1, 3.2, -0.2, 0.2, z, z + .2)
        kes.append(on40 ^ b)
        boya.append(("beyaz", on90 ^ union([b.translate([0, .04, .04]), b.translate([0, -.04, -.04])])))
    g -= union(kes)
    # babalar ve mapalar (alcak, pahli)
    cik = []
    for u, y in ((3.6, .75), (17.8, .9), (41.2, .85), (55.0, .55)):
        for s in (1, -1):
            zt = float(np.interp(u, KU[0], KU[2]))
            a = [(X(u) + dx, s * y * K + dy, Z(zt) - 0.5) for dx in (-0.9, 0.9) for dy in (-0.5, 0.5)]
            b = [(X(u) + dx, s * y * K + dy, Z(zt) + 0.45) for dx in (-0.4, 0.4) for dy in (-0.3, 0.3)]
            cik.append(hull(a + b))
    cik = union(cik)
    boya.append(("koyu", cik))
    return g + cik, boya


# ------------------------------------------------------------ pervane, kama, stand
def kanat():
    """Orak bicimli, yatik tek kanat. Alt kenari gobegin arka ucuyla ayni duzlemde; yuzeyler dikten 40 derece."""
    rr = np.linspace(1.1, 5.3, 22)
    halka = []
    for r in rr:
        boy = np.interp(r, [1.1, 2.6, 4.0, 4.8, 5.3], [1.9, 2.2, 1.8, 1.2, 0.5])
        en = np.interp(r, [1.1, 2.6, 4.0, 4.8, 5.3], [1.1, 1.15, 1.05, 0.9, 0.9])
        supurme = -math.radians(42) * ((r - 1.1) / 4.2) ** 1.6
        nokta = []
        for t in (0.0, 0.5, 1.0):
            a = supurme + t * boy / (r * math.tan(math.radians(50)))
            nokta += [(t * boy, r * math.cos(b), r * math.sin(b)) for b in (a - en / 2 / r, a + en / 2 / r)]
        halka.append(nokta)
    return union(hull(a + b) for a, b in zip(halka, halka[1:]))


def pervane():
    """Temsili 7 kanatli pervane. x: X(UK) - gobek boyu .. X(UK)."""
    x1 = X(UK)
    x0 = X(LOA)
    hub = Manifold.cylinder(x1 - x0, 1.15, 2.0, 48).rotate([0, 90, 0]).translate([x0, 0, 0])
    k = kanat()
    kanatlar = union(k.rotate([i * 360 / 7, 0, 0]) for i in range(7)).translate([x0, 0, 0])
    pim = Manifold.batch_hull([px(PPIM, x1 - 0.01, x1 + PPIM_L - CH), px(grow(PPIM, -CH * 0.7), x1 + PPIM_L - 0.01, x1 + PPIM_L)])
    return hub + kanatlar + pim


def text_cs(text, cap):
    """Arial Bold konturu; x ortalanmis, taban cizgisi y=0, buyuk harf yuksekligi cap."""
    prop = FontProperties(fname=FONT_FILE)
    k = cap / TextPath((0, 0), "H", size=1000, prop=prop).get_extents().height
    polys = [p[:-1] for p in TextPath((0, 0), text, size=1000, prop=prop).to_polygons(closed_only=True)]
    cs = CrossSection()
    for q in polys:                                                     # cift-tek dolgu
        c = poly([tuple(v) for v in q])
        cs = (cs - c) + (c - cs)
    cs = cs.scale([k, k])
    x0, _, x1, _ = cs.bounds()
    return cs.translate([-(x0 + x1) / 2, 0])


BX0, BX1, BW = -46.0, 72.0, 36.0
ZT = Z(KEEL) - 7.0       # taban ustu
BH = 4.0


def stand():
    f = 0.6
    def kat(d, z):
        return [(x, y, z) for x in (BX0 + d, BX1 - d) for y in (-BW / 2 + d, BW / 2 - d)]
    s = hull(kat(f, ZT - BH) + kat(0, ZT - BH + f)) + hull(kat(0, ZT - BH + f) + kat(0, ZT - f) + kat(f, ZT))
    disari = loft(-CL / K)
    pimler = []
    for u, lx, ly in (SP1, SP2):
        x = X(u)
        ayak = hull([(x + dx, y, ZT - 0.01) for dx in (-4.5, 4.5) for y in (-9.0, 9.0)] +
                    [(x + dx, y, Z(KEEL) + 4.0) for dx in (-3.0, 3.0) for y in (-9.0, 9.0)])
        s += ayak - disari
        zk = Z(KEEL) - CL - 0.6
        a = [(x + dx, dy, zk) for dx in (-lx / 2, lx / 2) for dy in (-ly / 2, ly / 2)]
        b = [(x + dx, dy, Z(KEEL) + SP_H - CH) for dx in (-lx / 2, lx / 2) for dy in (-ly / 2, ly / 2)]
        c = [(x + dx, dy, Z(KEEL) + SP_H) for dx in (-lx / 2 + CH, lx / 2 - CH) for dy in (-ly / 2 + CH, ly / 2 - CH)]
        pimler.append(hull(a + b) + hull(b + c))
    s += union(pimler)
    ad = text_cs("TCG P\u0130R\u0130RE\u0130S  S-330", 4.2).translate([(BX0 + BX1) / 2 - 6, -BW / 2 + 2.6])
    ots = text_cs("OTS", 2.0).translate([BX1 - 7.0, -BW / 2 + 2.6])
    yazi = (ad + ots).extrude(0.45).translate([0, 0, ZT - 0.05])
    s += yazi
    return merge(s), [("yazi", yazi - mbox(BX0, BX1, -BW, BW, ZT - 5, ZT))]


def stand_yuvasi():
    out = []
    for u, lx, ly in (SP1, SP2):
        x, a, b = X(u), lx / 2 + CL, ly / 2 + CL
        z0, z1 = Z(KEEL) - 1.0, Z(KEEL) + SP_DEEP
        out.append(mbox(x - a, x + a, -b, b, z0, z1))
        out.append(hull([(x + i * (a + CH), j * (b + CH), Z(KEEL) - 0.01) for i in (-1, 1) for j in (-1, 1)] +
                        [(x + i * a, j * b, Z(KEEL) + CH) for i in (-1, 1) for j in (-1, 1)]))
    return union(out)


# ------------------------------------------------------------ parcalar
def build():
    g, gboya = govde()
    yuva = yelken_ayak(CL, Z(DECK) - GOMME - CL, Z(DECK) + 3.0)
    yuva += yelken_ayak(CL + CH, Z(DECK) - 0.02, Z(DECK) + 3.0)
    g -= union([yuva, bas_dumen_yuvasi(1), bas_dumen_yuvasi(-1), stand_yuvasi()])

    big = 40.0
    on = (g ^ mbox(X(U1), X(-3), -big, big, -big, big)) - dumen_agzi()
    arka = g ^ mbox(X(U2), X(U1), -big, big, -big, big)
    kic = (g ^ mbox(X(UE) - 1, X(U2), -big, big, -big, big)) + kuyruk() + (kic_dumenleri() - mbox(X(U2), 200, -big, big, -big, big))

    on -= socketx(KAMA, X(U1), KAMA_L + 0.2, 1)
    arka -= socketx(KAMA, X(U1), KAMA_L + 0.2, -1)
    arka -= socketx(PIM, X(U2), PIM_L + 0.25, 1)
    kic += pinx(PIM, X(U2) - CH, X(U2) + PIM_L)
    kic -= socketx(PPIM, X(UK), PPIM_L + 0.3, 1)

    yel, yboya = yelken()
    st, sboya = stand()
    kama = pinx(KAMA, X(U1) - KAMA_L, X(U1) + KAMA_L)
    dumen = bas_dumen(1)
    perv = pervane()

    parts = {"1_on_govde": on, "2_arka_govde": arka, "3_kic_dumenleri": kic, "4_yelken": yel,
             "5_bas_dumen_iskele": dumen, "6_bas_dumen_sancak": bas_dumen(-1), "7_pervane": perv, "8_kama": kama,
             "9_stand": st}
    paint = {"1_on_govde": gboya + [dumen_agzi_boyasi()], "2_arka_govde": gboya, "3_kic_dumenleri": gboya, "4_yelken": yboya, "9_stand": sboya}
    base = dict.fromkeys(parts, "govde")
    base["7_pervane"] = "bronz"
    base["9_stand"] = "stand"
    return {n: merge(m) for n, m in parts.items()}, paint, base


def layers(m, paint, base):
    """Parcayi renk hacimlerine bol (cakismasiz, sirayla)."""
    out, rest = {}, m
    by = {}
    for col, reg in paint:
        by.setdefault(col, []).append(reg)
    for col, regs in by.items():
        take = merge(rest ^ union(regs))
        if take.volume() > 0.02:
            out[col] = take
        rest -= union(regs)
    out[base] = merge(rest)
    return out


# ------------------------------------------------------------ disa aktarma
def rot(rows):
    return [r + [0] for r in rows]


BURUN_YUKARI = rot([[0, 0, -1], [0, 1, 0], [1, 0, 0]])
KIC_YUKARI = rot([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
DUZ = rot([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
TERS = rot([[1, 0, 0], [0, -1, 0], [0, 0, -1]])
PRINT = {"1_on_govde": BURUN_YUKARI, "2_arka_govde": KIC_YUKARI, "3_kic_dumenleri": BURUN_YUKARI, "4_yelken": DUZ,
         "5_bas_dumen_iskele": DUZ, "6_bas_dumen_sancak": DUZ, "7_pervane": BURUN_YUKARI, "8_kama": TERS, "9_stand": DUZ}
STAND = "9_stand"
# takma yonunun tersi (parcalar gorunumu ve gecme kontrolu)
EXPLODE = {"1_on_govde": [14, 0, 0], "2_arka_govde": [-8, 0, 0], "3_kic_dumenleri": [-22, 0, 0], "4_yelken": [0, 0, 30],
           "5_bas_dumen_iskele": [14, 16, 0], "6_bas_dumen_sancak": [14, -16, 0], "7_pervane": [-34, 0, 0],
           "8_kama": [3, 0, 26], "9_stand": [0, 0, -26]}


def write_stl(m, path):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3].astype(np.float32)
    t = np.asarray(mesh.tri_verts)
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    n = np.cross(b - a, c - a)
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    d = np.zeros(len(t), dtype=[("n", "<f4", 3), ("a", "<f4", 3), ("b", "<f4", 3), ("c", "<f4", 3), ("x", "<u2")])
    d["n"], d["a"], d["b"], d["c"] = n, a, b, c
    with open(path, "wb") as f:
        f.write(b"TCG PIRIREIS 1:350".ljust(80, b" "))
        f.write(struct.pack("<I", len(t)))
        f.write(d.tobytes())


def clean(m):
    """float32'ye yuvarlaninca cakisan noktalari onceden birlestir."""
    mesh = m.to_mesh()
    v = np.round(np.asarray(mesh.vert_properties)[:, :3].astype(float) * 1000) / 1000
    t = np.asarray(mesh.tri_verts)
    uv, inv = np.unique(v, axis=0, return_inverse=True)
    t = inv.reshape(-1)[t]
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 2] != t[:, 0])]
    r = Manifold(Mesh(vert_properties=uv.astype(np.float32), tri_verts=t.astype(np.uint32)))
    return r if not r.is_empty() else m


def main(out):
    stl, lay = os.path.join(out, "renksiz_STL"), os.path.join(out, "_katman")
    for d in (stl, lay):
        os.makedirs(d, exist_ok=True)
    parts, paint, base = build()
    half = mbox(-200, 200, -100, 0, -100, 100)
    for n, m in parts.items():
        pm = m.transform(PRINT[n])
        bb = pm.bounding_box()
        pm = pm.translate([-(bb[0] + bb[3]) / 2, -(bb[1] + bb[4]) / 2, -bb[2]])
        pm = clean(pm.simplify(0.005))
        bb = pm.bounding_box()
        pm = pm.translate([0, 0, -bb[2]])
        print(f"{n}: hacim={pm.volume():.0f} parca={len(pm.decompose())} "
              f"boyut={[round(bb[i + 3] - bb[i], 1) for i in range(3)]}")
        write_stl(pm, os.path.join(stl, f"{n}.stl"))
        for col, lm in layers(m, paint.get(n, []), base[n]).items():
            write_stl(lm, os.path.join(lay, f"{n}__{col}.stl"))
        write_stl(m - half, os.path.join(lay, f"kesit__{n}.stl"))
        write_stl(m, os.path.join(lay, f"monte__{n}.stl"))
    json.dump({"names": [n for n in parts if n != STAND], "stand": STAND, "explode": EXPLODE},
              open(os.path.join(lay, "yerlesim.json"), "w"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
