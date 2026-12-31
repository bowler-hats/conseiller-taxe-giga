// Screens compared before and after a pull request (shared workflow before-after.yml): the panel on a stand-in for the game's
// page (dev/tests/page-factice.mjs: made-up shop and savings, no request) and the installation page.
const best = (page) => page.waitForSelector('#tagAdv .now');
const detail = async (page) => {
  await best(page);
  // On a phone the panel opens reduced: unfold it first.
  if (!(await page.isVisible('#tagAdv [data-a="det"]'))) await page.click('#tagAdv [data-a="min"]');
  await page.click('#tagAdv [data-a="det"]');
};
export default {
  title: 'Conseiller Taxe au Giga',
  paths: ['conseiller.js', 'conseiller.user.js', 'dev/page-install.html', 'index.html', 'polices'],
  prepare: 'node dev/tests/page-factice.mjs avant-apres-page',
  root: 'avant-apres-page',
  time: '2026-11-03T12:00:00Z',
  views: [
    { name: 'Panneau', url: 'panneau.html', steps: best },
    { name: 'Panneau, détail ouvert', url: 'panneau.html?detail', steps: detail },
    { name: 'Page d’installation', url: 'index.html' },
  ],
};
