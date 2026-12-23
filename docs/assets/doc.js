// Tableaux larges : défilement horizontal dans leur cadre, atteignable au clavier.
for (const t of document.querySelectorAll('.texte table')) {
  const cadre = document.createElement('div');
  cadre.className = 'defile';
  cadre.tabIndex = 0;
  t.replaceWith(cadre);
  cadre.append(t);
}

// Diagrammes mermaid : chargés seulement sur les pages qui en ont.
const blocs = [...document.querySelectorAll('.texte .language-mermaid')]
  .filter((b) => !b.parentElement.closest('.language-mermaid'));
if (blocs.length) {
  const { default: mermaid } = await import(
    'https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.esm.min.mjs'
  );
  mermaid.initialize({ startOnLoad: false, theme: 'neutral' });
  const noeuds = blocs.map((b) => {
    const n = document.createElement('div');
    n.className = 'diagramme';
    n.textContent = b.textContent;
    (b.closest('pre') ?? b).replaceWith(n);
    return n;
  });
  await mermaid.run({ nodes: noeuds });
}
