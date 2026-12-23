// Rejoue le tir calculé par outils/dimensionnement.py (tir.json) sur le dessin à l'échelle.
// Seule la montée est calculée ; la retombée et le retour sont illustrés.
const $ = (id) => document.getElementById(id);
const donnees = await (await fetch(new URL('tir.json', import.meta.url))).json();

const BAS = [588, 600];
const HAUT = [400, 90];
const MARGE_HAUTE = 0.8;
const surPataras = (m) => BAS.map((b, i) => b + ((HAUT[i] - b) * m) / donnees.pataras);
const fr = (n, d) => n.toFixed(d).replace('.', ',');

function dessiner(x) {
  const [px, py] = surPataras(donnees.verrou + x);
  $('s-epouvantail').setAttribute('transform', `translate(${px} ${py})`);

  // Sandow : droit tant qu'il est tendu, en boucle quand il est plus long que l'écart.
  const [ax, ay] = surPataras(donnees.pataras - MARGE_HAUTE);
  const [bx, by] = surPataras(donnees.verrou + donnees.epouvantail + x);
  const mou = Math.max(0, donnees.sandow_repos - (donnees.sandow_tendu - x));
  $('s-sandow').setAttribute('d',
    `M${ax} ${ay}Q${(ax + bx) / 2 + mou * 14} ${(ay + by) / 2 + mou * 20} ${bx} ${by}`);

  const [tx, ty] = [572, 588];
  const creux = 10 + 3 * x;
  $('s-rappel').setAttribute('d',
    `M${px} ${py}Q${(px + tx) / 2 + creux} ${(py + ty) / 2 + creux} ${tx} ${ty}`);
}

function afficher(t, x, v) {
  $('m-t').textContent = fr(t, 2);
  $('m-x').textContent = fr(x, 1);
  $('m-v').textContent = fr(v, 1);
}

function lire(courbe, t) {
  const i = courbe.findIndex((p) => p[0] >= t);
  if (i < 0) return courbe.at(-1);
  if (i === 0) return courbe[0];
  const [a, b] = [courbe[i - 1], courbe[i]];
  const k = (t - a[0]) / (b[0] - a[0] || 1);
  return a.map((q, j) => q + (b[j] - q) * k);
}

// Appelle etape(secondes) à chaque image, jusqu'à la durée donnée.
const animer = (duree, etape) => new Promise((fini) => {
  const debut = performance.now();
  requestAnimationFrame(function image(maintenant) {
    const t = Math.min(Math.max(0, (maintenant - debut) / 1000), duree);
    etape(t);
    if (t < duree) requestAnimationFrame(image); else fini();
  });
});

$('commandes').addEventListener('submit', async (e) => {
  e.preventDefault();
  if ($('tirer').getAttribute('aria-disabled') === 'true') return;
  $('tirer').setAttribute('aria-disabled', 'true');
  const tir = donnees.tirs[new FormData(e.target).get('sandow')];
  const lenteur = $('ralenti').checked ? 5 : 1;
  const [duree, sommet] = tir.courbe.at(-1);
  const vMax = Math.max(...tir.courbe.map((p) => p[2]));

  $('phase').textContent = 'Tir';
  await animer(duree * lenteur, (s) => {
    const [t, x, v] = lire(tir.courbe, s / lenteur);
    dessiner(x);
    afficher(t, x, v);
  });
  $('phase').textContent = tir.atteint
    ? `Butée haute atteinte en ${fr(duree, 1)} s, pointe à ${fr(vMax, 1)} m/s.`
    : `Arrêt à ${fr(sommet, 1)} m en ${fr(duree, 1)} s, pointe à ${fr(vMax, 1)} m/s.`;
  await animer(3.5, (s) => dessiner(
    tir.repos + (sommet - tir.repos) * Math.exp(-1.3 * s) * Math.cos(3.2 * s)));
  const depart = tir.repos + (sommet - tir.repos) * Math.exp(-1.3 * 3.5) * Math.cos(3.2 * 3.5);
  await animer(3, (s) => dessiner(depart * (1 - s / 3)));
  $('phase').textContent += ' Le retour est accéléré : en vrai, réarmer prend 2 min 30.';
  $('tirer').removeAttribute('aria-disabled');
});

dessiner(0);
$('commandes').hidden = false;
$('mesures').hidden = false;
