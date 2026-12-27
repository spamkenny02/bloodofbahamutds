# Alpha 138 — Écran de sauvegarde et titre `1-2`

## Corrections texte appliquées (3 entrées)

| Entrée | Ancien texte | Largeur | Nouveau texte | Largeur |
| --- | --- | ---: | --- | ---: |
| `data/text/txt_menu.dtx/18255662/0` | `Sauvegarder` | `80 px` | `Sauv.` | `36 px` |
| `data/text/txt_menu.dtx/1823cf72/0` | `Retour` | `43 px` | `Ret.` | `27 px` |
| `data/text/txt_quest.dtx/1814b424/0` | `1-2 Le départ d’un héros` | `167 px` | `1-2 Le héros part` | `121 px` |

*(Le libellé `Prochain niveau` présent sur la capture était déjà corrigé en `Niv. suiv.` depuis Alpha 131.)*

## Éléments graphiques (hors `.dtx`)

- **`- SAVE DATA -`** et **`- NEXT MISSION -`** sont des en-têtes **graphiques 2D** intégrés aux ressources d’interface (comme `- EXPERIENCE -`, `- COMBAT LOG -`, `- MATERIALS -` et `MISSION CLEAR!`).

## Empreintes

- ROM Alpha 138 : CRC32 `3014922E`, SHA-256 `102ce57b81a7953decbb84a16baec4361eeee95e46fcb63374558a980ef49cb9`.
- Patch `patches/bahamut-fr-alpha-138.xdelta` : `203 169` octets, SHA-256 `76675ad5588b23377a4249864751913de85bd833f5099ac07f197c7a59b27c77`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
