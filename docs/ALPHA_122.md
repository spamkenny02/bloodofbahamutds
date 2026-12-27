# Alpha 122 — Mise en page des dialogues

La vidéo melonDS a montré deux répliques dont certaines lignes dépassaient la largeur réelle de la boîte. Cette version les recompose avec des lignes plus courtes, sans modifier les codes de contrôle.

- `data/event/event_txt.dpk/11f0e92a/28/1` : sagesse et force réparties sur trois lignes.
- `data/event/event_txt.dpk/11f0e92a/43/1` : phrase sur plusieurs lignes courtes, contrôles FF53 conservés.

Les lignes mesurables restent sous 160 pixels. Les expansions dynamiques restent non mesurables automatiquement. La vidéo confirme le défaut de l’Alpha 121 ; cette version doit encore être observée en jeu pour valider la boîte réelle.

CRC32 ROM : `4453B46B`. SHA-256 ROM : `6737fb4f82f3a352ed02770bdf1e6ed26418b33a091988038b86c489ecd615a0`.
Patch : 200536 octets, SHA-256 `e4cc65562cd0ed45debaf16c1b6137177e72f4c96165f95a3587b2c65fb36c33`.

```powershell
xdelta3 -d -s jp.nds patches/bahamut-fr-alpha-121.xdelta fr-alpha-122.nds
```
