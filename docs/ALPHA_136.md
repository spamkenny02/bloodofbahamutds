# Alpha 136 — Alignement du `a` minuscule dans la police principale

## Cause

Dans la police NFTR clé `1` (11×12), le glyphe natif japonais pleine chasse `a` (`0x8281`) occupait les lignes **`3..9`** alors que `c`, `e`, `m`, `n`, `o`, `s`, `u`, `x` occupent les lignes **`5..9`**. Il dépassait donc de 2 pixels vers le haut.

## Correctif

Dans [french_font.py](../tools/french_font.py), le bitmap de `0x8281` dans la NFTR clé `1` est abaissé aux lignes **`5..9`** avec son contour noir 8-connexe (valeur `1`). Sa largeur et son avance **`(0, 8, 8)`** restent strictement inchangées : aucune mise en page du jeu ne bouge.

## Empreintes

- ROM Alpha 136 : CRC32 `E25D90F7`, SHA-256 `3b91dec630f44b0a5babe41d749863c89e22e6df6fd9b418b8733bb8afa6ee58`.
- Patch `patches/bahamut-fr-alpha-136.xdelta` : `203 168` octets, SHA-256 `f12bf910dd6e603bdd594e37471801c499200e760fd604f2013481da1daa060d`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
