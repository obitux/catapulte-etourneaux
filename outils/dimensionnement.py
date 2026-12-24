#!/usr/bin/env python3
"""Dimensionnement de la boucle motorisée : durée d'un passage, effort, moteur, tension du bout.

Usage :
    python3 outils/dimensionnement.py                  # valeurs de la spécification
    python3 outils/dimensionnement.py --pataras 14.6   # après mesure sur le bateau
    python3 outils/dimensionnement.py --vitesse 4
    python3 outils/dimensionnement.py --svg docs/schemas/profil-passage.svg
    python3 outils/dimensionnement.py --json docs/assets/passage.json   # animation du site

Modèle : l'épouvantail accélère, avance à vitesse constante, puis freine. L'adhérence du bout sur
la poulie motrice suit la formule du cabestan. Ce sont des ordres de grandeur, à recaler sur le
premier essai filmé.
"""
import argparse
import json
import math
from dataclasses import dataclass, replace

G = 9.81
RHO_AIR = 1.225


@dataclass(frozen=True)
class Config:
    pataras: float = 15.1        # m, de la cadène à la tête de mât (estimé)
    hauteur_mat: float = 14.17   # m, cote I du Melody
    marge_haute: float = 0.8     # m, du haut du pataras à la poulie haute
    marge_basse: float = 1.6     # m, de la cadène au bas de l'épouvantail en attente
    pied_boucle: float = 0.5     # m, de la cadène à la poulie motrice
    epouvantail: float = 0.5     # m, longueur de l'épouvantail
    garde_haute: float = 1.0     # m, entre l'arrêt normal et la poulie haute
    masse: float = 0.35          # kg, épouvantail et mousquetons
    bout_g_m: float = 7.0        # g/m, polyester tressé de 3 mm
    masse_rotor: float = 0.25    # kg, inertie du moteur ramenée au bout (estimée)
    cda: float = 0.02            # m2, surface de traînée
    frottement: float = 2.0      # N, mousquetons, poulie haute et anneau
    vitesse: float = 5.0         # m/s
    acceleration: float = 10.0   # m/s2, au départ comme au freinage
    diametre: float = 0.040      # m, poulie motrice
    tension: float = 30.0        # N par brin, au repos
    rendement: float = 0.65      # moteur et électronique
    batterie: float = 12.0       # V

    @property
    def cos(self):
        return self.hauteur_mat / self.pataras

    @property
    def course(self):
        return self.pataras - self.marge_haute - self.marge_basse - self.epouvantail - self.garde_haute

    @property
    def boucle(self):
        return 2 * (self.pataras - self.marge_haute - self.pied_boucle) + math.pi * self.diametre

    @property
    def masse_mobile(self):
        return self.masse + self.bout_g_m / 1000 * self.boucle + self.masse_rotor

    @property
    def effort_croisiere(self):
        # Les deux brins s'équilibrent : seul le poids de l'épouvantail compte.
        return self.masse * G * self.cos + self.frottement + 0.5 * RHO_AIR * self.cda * self.vitesse ** 2

    @property
    def effort_max(self):
        return self.effort_croisiere + self.masse_mobile * self.acceleration

    @property
    def duree(self):
        return self.course / self.vitesse + self.vitesse / self.acceleration

    def adherence(self, mu):
        """Effort (N) au-delà duquel le bout patine, sur un demi-tour de poulie."""
        r = math.exp(mu * math.pi)
        return 2 * self.tension * (r - 1) / (r + 1)

    def position(self, t):
        """Position (m) et vitesse (m/s) t secondes après le départ, à la montée."""
        v, a, fin = self.vitesse, self.acceleration, self.duree
        if t < v / a:
            return a * t * t / 2, a * t
        if t < fin - v / a:
            return v * t - v * v / (2 * a), v
        reste = max(0.0, fin - t)
        return self.course - a * reste * reste / 2, a * reste

    def temps_pour(self, x):
        d = self.vitesse ** 2 / (2 * self.acceleration)
        if x <= d:
            return math.sqrt(2 * x / self.acceleration)
        return self.vitesse / self.acceleration + (x - d) / self.vitesse


def fr(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def rapport(c):
    assert c.course > c.vitesse ** 2 / c.acceleration, "course trop courte pour atteindre cette vitesse"
    print(f"Pataras {fr(c.pataras)} m, course {fr(c.course)} m, boucle de {fr(c.boucle)} m\n")
    print("| Vitesse | 3 m en | Montée | Effort en croisière | Effort maximal | Puissance maximale | Choc à pleine vitesse |")
    print("|---|---|---|---|---|---|---|")
    for v in sorted({2.0, 3.5, c.vitesse}):
        q = replace(c, vitesse=v)
        print(f"| {fr(v)} m/s | {fr(q.temps_pour(3), 2)} s | {fr(q.duree)} s | {fr(q.effort_croisiere)} N "
              f"| {fr(q.effort_max)} N | {q.effort_max * v:.0f} W | {fr(0.5 * q.masse * v * v)} J |")
    tours = c.vitesse / (math.pi * c.diametre) * 60
    couple = c.effort_max * c.diametre / 2
    elec = lambda f: f * c.vitesse / c.rendement / c.batterie
    print(f"\nPoulie motrice Ø {c.diametre * 1000:.0f} mm : {tours:.0f} tr/min, couple maximal {fr(couple, 2)} N.m")
    print(f"Courant : {fr(elec(c.effort_croisiere))} A en croisière, {fr(elec(c.effort_max))} A au maximum")
    print(f"Visseuse et poulie de 70 mm : {fr(1400 / 60 * math.pi * .07)} m/s à 1400 tr/min, "
          f"{fr(1900 / 60 * math.pi * .07)} m/s à 1900 tr/min")
    print(f"Tension {c.tension:.0f} N par brin, soit {2 * c.tension:.0f} N sur la drisse")
    for nom, mu in (("sec, poulie caoutchoutée", 0.4), ("mouillé", 0.2)):
        print(f"Le bout patine au-delà de {c.adherence(mu):.0f} N ({nom}, frottement {fr(mu)})")


def svg(c, chemin):
    """Graphique distance et vitesse, à 5 et 2 m/s."""
    cas = [(c, "#D85A30", f"{fr(c.vitesse, 0)} m/s, visé"), (replace(c, vitesse=2.0), "#14607F", "2 m/s, à la main")]
    W, H, x0, w, h, t_max = 760, 395, 60, 280, 230, 6.0
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         'font-family="sans-serif" font-size="12" fill="#2C2C2C" role="img">'
         '<title>Distance et vitesse pendant la montée</title>',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         '<text x="24" y="28" font-size="15" font-weight="bold">Montée calculée</text>']
    for i, (_, col, nom) in enumerate(cas):
        o.append(f'<path d="M{24 + i * 170} 48h22" stroke="{col}" stroke-width="2.5"/>'
                 f'<text x="{52 + i * 170}" y="52">{nom}</text>')
    for p, (titre, idx, y_max, pas) in enumerate([("Distance le long du pataras (m)", 0, 12, 3), ("Vitesse (m/s)", 1, 6, 1)]):
        gx, gy = x0 + p * (w + 90), 90
        X = lambda t: gx + t / t_max * w
        Y = lambda y: gy + h - y / y_max * h
        o.append(f'<text x="{gx - 30}" y="{gy - 14}" font-weight="bold">{titre}</text>')
        for y in range(0, y_max + 1, pas):
            o.append(f'<path d="M{gx} {Y(y):.1f}h{w}" stroke="#E3E3E3"/>'
                     f'<text x="{gx - 8}" y="{Y(y) + 4:.1f}" text-anchor="end" fill="#5E5E5E">{y}</text>')
        for n in range(int(t_max) + 1):
            o.append(f'<text x="{X(n):.1f}" y="{gy + h + 18}" text-anchor="middle" fill="#5E5E5E">{n}</text>')
        o.append(f'<text x="{gx + w}" y="{gy + h + 36}" text-anchor="end" fill="#5E5E5E">secondes après le départ</text>')
        for q, col, _ in cas:
            pts = [(q.duree * i / 80, q.position(q.duree * i / 80)[idx]) for i in range(81)]
            o.append('<polyline points="' + " ".join(f"{X(t):.1f},{Y(y):.1f}" for t, y in pts)
                     + f'" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<text x="24" y="{H - 10}" fill="#5E5E5E" font-size="11">Calcul, pas une mesure. '
             'Source : outils/dimensionnement.py</text></svg>')
    with open(chemin, "w", encoding="utf-8") as f:
        f.write("\n".join(o) + "\n")


def exporter_json(c, chemin):
    """Courbes de montée rejouées par la page d'accueil du site."""
    passages = {}
    for nom, v in (("rapide", c.vitesse), ("lent", 2.0)):
        q = replace(c, vitesse=v)
        n = math.ceil(q.duree / 0.05)
        passages[nom] = [[round(q.duree * i / n, 3), *(round(y, 3) for y in q.position(q.duree * i / n))]
                         for i in range(n + 1)]
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump({"pataras": c.pataras, "attente": c.marge_basse, "passages": passages}, f, separators=(",", ":"))
        f.write("\n")


def main():
    p = argparse.ArgumentParser(description="Dimensionnement de la boucle motorisée")
    p.add_argument("--pataras", type=float, help="longueur mesurée, en mètres")
    p.add_argument("--masse", type=float, help="masse de l'épouvantail, en kg")
    p.add_argument("--vitesse", type=float, help="vitesse visée, en m/s")
    p.add_argument("--tension", type=float, help="tension de chaque brin au repos, en N")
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
