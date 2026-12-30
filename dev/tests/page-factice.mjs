// Writes into <folder> what the before/after compares: a stand-in for the game's page (only the elements the script reads, no
// image nor text of the game) where conseiller.js runs, and the installation page with its fonts.
import { cpSync, copyFileSync, mkdirSync, writeFileSync } from 'node:fs';
const out = process.argv[2];
const owned = { doigt: 36, stagiaire: 39, chat: 35, hamster: 32, souris: 25, bot: 27, fax: 22, commission: 18, gant: 20, satellite: 9 };
const price = { doigt: 10, stagiaire: 15, chat: 100, hamster: 600, souris: 500, bot: 6000, fax: 6e4, commission: 6e5, gant: 15e4, satellite: 5e6 };
const wallet = 20600000;
const int = (n) => new Intl.NumberFormat('fr-FR').format(n);
const big = (n) => (n < 1e6 ? int(Math.floor(n)) : `${new Intl.NumberFormat('fr-FR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(n / 1e6)} M`);
const items = Object.entries(owned).map(([id, n]) => {
  const cost = Math.ceil(price[id] * 1.15 ** n);
  return `<button class="item" data-id="${id}"${wallet < cost ? ' disabled' : ''}>${id} <b class="own">×${n}</b> <small class="price">💰 ${big(cost)}</small></button>`;
}).join('\n');
mkdirSync(out, { recursive: true });
copyFileSync('conseiller.js', `${out}/conseiller.js`);
copyFileSync('index.html', `${out}/index.html`);
cpSync('polices', `${out}/polices`, { recursive: true });
writeFileSync(`${out}/panneau.html`, `<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Page factice</title><style>body{font:16px system-ui;margin:24px}#shop{display:grid;gap:8px;max-width:420px}.item{padding:10px;text-align:left}</style>
<p><b id="wallet">${big(wallet)}</b> <span id="perClick"></span></p><p id="buffChip" hidden></p><button id="goldBill" hidden></button>
<p><button id="taxBtn">TAXER</button> <button id="stickyTax">T</button></p><div id="shop">${items}</div><script src="conseiller.js"></script></html>
`);
