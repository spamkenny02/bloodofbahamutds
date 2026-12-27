# Alpha 130 — Résidus anglais, libellé de menu et balises de nom

## Ce qui a été corrigé (52 entrées)

1. **5 dialogues encore en anglais + 1 réplique à syntaxe cassée** dans `data/event/event_txt.dpk/123d4215/` :
   - `103/1`, `104/1`, `105/1`, `106/1`, `110/1` traduits intégralement depuis le japonais.
   - `108/1` réécrit pour replacer correctement la balise `<FF55><FF30>...`.
2. **1 libellé de menu dépassant 200 px** :
   - `data/text/txt_menu.dtx/182492c2/0` : « Chercher des alliés (multijoueur) » (`208 px`) → « Chercher des alliés (multi) » (`168 px`), fidèle au japonais `仲間を募集する（マルチ）`.
3. **11 dialogues à balise de nom corrompue** relus et réécrits depuis le japonais :
   - `11f0e92a/43/1`, `11f0e92a/45/1` (scène d’introduction), `12003339/62/1`, `120f7961/88/1`, `121eb81d/57/1`, `121ebf89/97/1`, `122dfa5d/64/1`, `122dfde4/103/1`, `122e01ca/126/1`, `123d3081/3/1`, `124c76a9/6/1`.
4. **34 espacements manquants** rétablis autour des balises `<FF5X><FF30>...` collées directement à un mot adjacent.

## Vérifications effectuées

- `0` caractère japonais restant dans `translations/alpha-130.json`.
- `0` fuite anglaise détectée.
- `0` double espace.
- `0` balise de nom collée directement à une lettre.
- `0` ligne > `195 px` dans `reports/build-alpha-130.json`.
- `52/52` entrées modifiées relues et vérifiées octet pour octet dans la ROM construite.
- Sections `ARM9`, `ARM7`, `OV9`, `OV7`, `FNT` strictement identiques à la base JP.
- Les 3 NFTR de `data/font.dpk` conservent le contour noir 8-connexe (valeur `1`) d’Alpha 129 sans régression.

## Points restant à surveiller

- Relecture linguistique manuelle des brouillons restants (environ 2 233 champs issus de la passe Alpha 120) et des **117 entrées** utilisant encore 4+ points (`....`) au lieu de `…`.
- Vérification des **12 ressources graphiques** différant entre JP et EN.
- Validation visuelle complète en émulateur MelonDS (introduction, menus, clavier AlphaNum, scène `123d4215`, combats, crédits).

## Empreintes

- ROM Alpha 130 : CRC32 `5D0FDAB0`, SHA-256 `97b887136cbb8fc73a0fcd44f31fbcd0f9e215bff6b7d9694d3cd8a2a122da59`.
- Patch `patches/bahamut-fr-alpha-130.xdelta` : `203 169` octets, SHA-256 `fa57e6fb0220e25ce7254639d609a25752f546aa72d2c543793b81f79c6d8caa`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
