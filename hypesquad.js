// HypeSquad Changer - browser console version (no token needed)
// Paste this whole file into the Discord console (discord.com/app, F12 -> Console).
// Change HOUSE_ID: 1 = Bravery, 2 = Brilliance, 3 = Balance

const HOUSE_ID = 1;

webpackRequire = webpackChunkdiscord_app.push([[Symbol()], {}, (r) => r]);
webpackChunkdiscord_app.pop();

let modules = webpackRequire.m;
let cache = webpackRequire.c;

function findByCode(src) {
  for (const [id, mod] of Object.entries(modules)) {
    if (mod.toString().includes(src)) {
      return cache[id].exports;
    }
  }
}

function findObjectFromKey(exports, key) {
  if (!exports) return;
  for (const exportKey in exports) {
    const obj = exports[exportKey];
    if (obj && obj[key]) return obj;
  }
}

const api = findObjectFromKey(
  findByCode('.set("X-Audit-Log-Reason",'),
  "patch",
);

const request = await api.post({
  url: "/hypesquad/online",
  body: { house_id: HOUSE_ID },
});
