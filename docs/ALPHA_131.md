# Alpha 131 — Correctifs d’écran MISSION CLEAR!

## Corrections appliquées (3 entrées)

Observées sur capture réelle dans MelonDS 1.1 :

| Entrée | Ancien texte | Largeur | Nouveau texte | Largeur |
| --- | --- | ---: | --- | ---: |
| `data/text/txt_quest.dtx/1814b41a/0` | `1-1 L’invocateur du destin` | `176 px` | `1-1 L’élu du destin` | `125 px` |
| `data/text/txt_menu.dtx/1824448e/0` | `Temps réalisé` | `85 px` | `Temps` | `38 px` |
| `data/text/txt_menu.dtx/1823cffe/0` | `Prochain niveau` | `102 px` | `Niv. suiv.` | `61 px` |

Budgets réels mesurés depuis la capture :
- Cadre du titre de mission (écran du haut) : `~135–138 px` utiles.
- Libellé `クリアタイム` (avant le chrono `01:26`) : `~70 px` utiles.
- Libellé `次のＬＶまで` (avant la barre de progression) : `~70 px` utiles.

## Note pour la suite

147 autres titres de mission dans `txt_quest.dtx` dépassent `120 px`. Ils devront être raccourcis progressivement en vérifiant les écrans où ils s’affichent.

## Confirmation visuelle du correctif Alpha 129

La capture MelonDS confirme que le contour noir des accents (`é` dans `Vérifie l’expérience gagnée.`, `Exp. gagnée`, `Temps réali`) est désormais identique aux glyphes natifs.

## Empreintes

- ROM Alpha 131 : CRC32 `EA776761`, SHA-256 `7bfc66633be0c8cb0836656c81eb330af5315117ec7d7479e6f459d1f146cbd2`.
- Patch `patches/bahamut-fr-alpha-131.xdelta` : `203 075` octets, SHA-256 `68ebe3cc237b6f83fa34cd2d74afc2dd0f52db1a9db84e09e6d444fd80c48563`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
