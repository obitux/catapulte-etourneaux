// Rejoue la montée calculée par outils/dimensionnement.py (passage.json) sur le dessin à l'échelle.
// La descente reprend la même courbe à l'envers.
const $ = (id) => document.getElementById(id);
const donnees = await (await fetch(new URL('passage.json', import.meta.url))).json();

const BAS = [588, 600];
const HAUT = [400, 90];
const PASSAGES = 2;
const surPataras = (m) => BAS.map((b, i) => b + ((HAUT[i] - b) * m) / donnees.pataras);
const fr = (n, d) => n.toFixed(d).replace('.', ',');

function dessiner(x) {
  $('s-epouvantail').setAttribute('transform', `translate(${surPataras(donnees.attente + x).join(' ')})`);
}

function afficher(t, x, v) {
  $('m-t').textContent = fr(t, 1);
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
  if ($('lancer').getAttribute('aria-disabled') === 'true') return;
  $('lancer').setAttribute('aria-disabled', 'true');
  const courbe = donnees.passages[new FormData(e.target).get('vitesse')];
  const lenteur = $('ralenti').checked ? 5 : 1;
  const duree = courbe.at(-1)[0];

  $('phase').textContent = `${PASSAGES} passages en cours`;
  for (let n = 0; n < 2 * PASSAGES; n++) {
    await animer(duree * lenteur, (s) => {
      const t = s / lenteur;
      const [, x, v] = lire(courbe, n % 2 ? duree - t : t);
      dessiner(x);
      afficher(n * duree + t, x, v);
    });
  }
  $('phase').textContent = `Chaque montée prend ${fr(duree, 1)} s. L'épouvantail est prêt à repartir.`;
  $('lancer').removeAttribute('aria-disabled');
});

dessiner(0);
$('commandes').hidden = false;
$('mesures').hidden = false;
