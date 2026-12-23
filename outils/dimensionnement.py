#!/usr/bin/env python3
"""Dimensionnement de la catapulte : simule un tir et calcule sandow, treuil et butée.

Usage :
    python3 outils/dimensionnement.py                  # valeurs de la spécification
    python3 outils/dimensionnement.py --pataras 14.6   # après mesure sur le bateau
    python3 outils/dimensionnement.py --svg docs/schemas/profil-tir.svg
    python3 outils/dimensionnement.py --json docs/assets/tir.json   # animation du site

Modèle : mouvement en une dimension le long du pataras. Le sandow est un ressort
linéaire dont une part de l'énergie est perdue. Ce sont des ordres de grandeur, à
recaler sur le premier essai filmé.
"""
import argparse
import json
import math
from dataclasses import dataclass, replace

G = 9.81
RHO_AIR = 1.225

# Marlow MA-DA-014, sandow gainé polyester : (g/m, N mini, N maxi) à 100 % d'allongement.
SANDOWS = {
    "1 x 4 mm": (12.5, 13, 20),
    "1 x 5 mm": (20.0, 20, 33),
    "2 x 4 mm": (25.0, 26, 40),
    "1 x 6 mm": (33.0, 27, 40),
}


@dataclass(frozen=True)
class Config:
    pataras: float = 15.1        # m, de la cadène à la tête de mât (estimé)
    hauteur_mat: float = 14.17   # m, cote I du Melody
    marge_haute: float = 0.8     # m, du haut du pataras au chariot haut
    marge_basse: float = 1.6     # m, de la cadène au verrou
    epouvantail: float = 0.5     # m, longueur de l'épouvantail
    garde_haute: float = 1.0     # m, entre la butée et le chariot haut
    masse: float = 0.35          # kg, épouvantail et mousquetons
    cda: float = 0.02            # m2, surface de traînée
    frottement: float = 1.0      # N, mousquetons sur le câble
    rendement: float = 0.80      # part de l'énergie du sandow restituée
    allongement: float = 1.0     # 1,0 = 100 %
    bout_g_m: float = 3.0        # g/m, bout de rappel
    rayon_tambour: float = 0.031  # m
    regime_charge: float = 28.0  # tr/min, moteur 5840-31ZY 12 V 212:1

    @property
    def cos(self):
        return self.hauteur_mat / self.pataras

    @property
    def sandow_tendu(self):
        return self.pataras - self.marge_haute - self.marge_basse - self.epouvantail

    @property
    def sandow_repos(self):
        return self.sandow_tendu / (1 + self.allongement)

    @property
    def course(self):
        return self.sandow_tendu - self.garde_haute


def tirer(c, f100, sandow_g_m, dt=1e-4):
    """Simule un tir. f100 : force du sandow (N) à 100 % d'allongement."""
    l0, k = c.sandow_repos, f100 / c.sandow_repos
    m_sandow = sandow_g_m / 1000 * l0
    x = v = t = v_max = 0.0
    courbe, t3 = [(0.0, 0.0, 0.0)], None
    while x < c.course and t < 5:
        allonge = max(0.0, c.sandow_tendu - x - l0)
        m_bout = c.bout_g_m / 1000 * x
        inertie = c.masse + m_sandow / 3 + m_bout
        poids = (c.masse + m_sandow / 2 + m_bout) * G * c.cos
        trainee = 0.5 * RHO_AIR * c.cda * v * v
        a = (c.rendement * k * allonge - poids - c.frottement - trainee) / inertie
        v += a * dt
        if v <= 0:
            break
        x += v * dt
        t += dt
        v_max = max(v_max, v)
        if t3 is None and x >= 3:
            t3 = t
        if len(courbe) * 0.01 <= t:
            courbe.append((t, x, v))
    courbe.append((t, x, max(v, 0.0)))
    atteint = x >= c.course
    v_fin = v if atteint else 0.0
    return {
        "atteint": atteint, "hauteur": x, "duree": t, "t3": t3, "v_max": v_max,
        "v_butee": v_fin, "e_butee": 0.5 * c.masse * v_fin ** 2,
        "e_stockee": 0.5 * f100 * l0, "courbe": courbe,
        "repos": c.sandow_tendu - l0 - (c.masse * G * c.cos) / k,
    }


def fr(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def rapport(c):
    print(f"Pataras {fr(c.pataras)} m, incliné de {math.degrees(math.acos(c.cos)):.0f}° sur la verticale")
    print(f"Verrou à {fr(c.marge_basse * c.cos, 2)} m au-dessus du pont")
    print(f"Sandow : {fr(c.sandow_repos, 2)} m au repos, {fr(c.sandow_tendu, 2)} m tendu")
    print(f"Course jusqu'à la butée : {fr(c.course)} m\n")
    print("| Sandow | Tension en bas | Énergie | v max | 3 m en | Arrivée | v butée | E butée | Repos |")
    print("|---|---|---|---|---|---|---|---|---|")
    for nom, (g_m, mini, maxi) in SANDOWS.items():
        for force in (mini, maxi):
            r = tirer(c, force, g_m)
            arrivee = f"butée en {fr(r['duree'])} s" if r["atteint"] else f"s'arrête à {fr(r['hauteur'])} m"
            t3 = f"{fr(r['t3'], 2)} s" if r["t3"] else "jamais"
            print(f"| {nom} | {force} N | {r['e_stockee']:.0f} J | {fr(r['v_max'])} m/s | {t3} | {arrivee} "
                  f"| {fr(r['v_butee'])} m/s | {r['e_butee']:.0f} J | {fr(r['repos'])} m |")
    print()
    vitesse = c.regime_charge / 60 * 2 * math.pi * c.rayon_tambour
    for force in (20, 33, 40):
        couple = (force - c.masse * G * c.cos + c.frottement) * c.rayon_tambour
        print(f"Treuil, sandow à {force} N : couple {fr(couple, 2)} N.m = {fr(couple / 0.0980665)} kgf.cm")
    print(f"Retour complet : {c.course / vitesse:.0f} s à {fr(vitesse, 2)} m/s")


def svg(c, chemin):
    """Position et vitesse pendant un tir : deux graphiques, un axe chacun."""
    g_m, mini, maxi = SANDOWS["1 x 5 mm"]
    tirs = [(maxi, "#534AB7", "5 mm fort (33 N)"), (mini, "#C2571F", "5 mm faible (20 N)")]
    res = [(tirer(c, f, g_m), col, nom) for f, col, nom in tirs]
    t_max = math.ceil(max(r["duree"] for r, *_ in res) * 5) / 5
    W, H, x0, w, h = 760, 395, 60, 270, 230
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif" font-size="12" fill="#2C2C2C" role="img">',
         "<title>Tir simulé : distance parcourue et vitesse, pour un sandow de 5 mm</title>",
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         '<text x="24" y="28" font-size="15" font-weight="bold">Tir simulé avec un sandow de 5 mm</text>']
    for i, (_, col, nom) in enumerate(res):
        o.append(f'<path d="M{24 + i * 170} 48h22" stroke="{col}" stroke-width="2.5"/>'
                 f'<text x="{52 + i * 170}" y="52">{nom}</text>')
    panneaux = [("Distance le long du pataras (m)", 1, 12, 3), ("Vitesse (m/s)", 2, 15, 5)]
    for p, (titre, idx, y_max, pas) in enumerate(panneaux):
        gx, gy = x0 + p * (w + 90), 90
        X = lambda t: gx + t / t_max * w
        Y = lambda y: gy + h - y / y_max * h
        o.append(f'<text x="{gx - 30}" y="{gy - 14}" font-weight="bold">{titre}</text>')
        for y in range(0, y_max + 1, pas):
            o.append(f'<path d="M{gx} {Y(y):.1f}h{w}" stroke="#E3E3E3"/>'
                     f'<text x="{gx - 8}" y="{Y(y) + 4:.1f}" text-anchor="end" fill="#5E5E5E">{y}</text>')
        for n in range(int(t_max / 0.5) + 1):
            o.append(f'<text x="{X(n * 0.5):.1f}" y="{gy + h + 18}" text-anchor="middle" fill="#5E5E5E">{fr(n * 0.5)}</text>')
        o.append(f'<text x="{gx + w}" y="{gy + h + 36}" text-anchor="end" fill="#5E5E5E">secondes après le tir</text>')
        if idx == 1:
            o.append(f'<path d="M{gx} {Y(c.course):.1f}h{w}" stroke="#878787" stroke-dasharray="4 4"/>'
                     f'<text x="{gx + 6}" y="{Y(c.course) - 5:.1f}" fill="#5E5E5E">butée haute, {fr(c.course)} m</text>')
        for r, col, _ in res:
            pts = " ".join(f"{X(q[0]):.1f},{Y(q[idx]):.1f}" for q in r["courbe"])
            o.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
            fin = r["courbe"][-1]
            o.append(f'<circle cx="{X(fin[0]):.1f}" cy="{Y(fin[idx]):.1f}" r="4" fill="{col}" stroke="#fff" stroke-width="2"/>')
    o.append(f'<text x="24" y="{H - 10}" fill="#5E5E5E" font-size="11">Calcul, pas une mesure. '
             'Source : outils/dimensionnement.py</text></svg>')
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("\n".join(o) + "\n")


def exporter_json(c, chemin):
    """Courbes du sandow retenu, rejouées par la page d'accueil du site."""
    g_m, mini, maxi = SANDOWS["1 x 5 mm"]
    tirs = {}
    for nom, force in (("fort", maxi), ("faible", mini)):
        r = tirer(c, force, g_m)
        tirs[nom] = {"force": force, "atteint": r["atteint"], "repos": round(r["repos"], 2),
                     "courbe": [[round(q, 3) for q in point] for point in r["courbe"]]}
    donnees = {"pataras": c.pataras, "verrou": c.marge_basse, "epouvantail": c.epouvantail,
               "sandow_repos": round(c.sandow_repos, 2), "sandow_tendu": round(c.sandow_tendu, 2),
               "course": round(c.course, 2), "tirs": tirs}
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(donnees, f, separators=(",", ":"))
        f.write("\n")


def main():
    p = argparse.ArgumentParser(description="Dimensionnement de la catapulte")
    p.add_argument("--pataras", type=float, help="longueur mesurée, en mètres")
    p.add_argument("--masse", type=float, help="masse de l'épouvantail, en kg")
    p.add_argument("--allongement", type=float, help="1.0 = 100 %%")
    p.add_argument("--svg", help="écrit aussi le graphique dans ce fichier")
    p.add_argument("--json", help="écrit aussi les courbes du site dans ce fichier")
    a = p.parse_args()
    c = replace(Config(), **{k: v for k, v in vars(a).items() if v is not None and k not in ("svg", "json")})
    rapport(c)
    if a.svg:
        svg(c, a.svg)
    if a.json:
        exporter_json(c, a.json)


if __name__ == "__main__":
    main()
