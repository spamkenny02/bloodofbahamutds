# Alpha 137 — Libellés du clavier de saisie

## Corrections texte appliquées (2 entrées)

| Entrée | Ancien texte | Largeur | Nouveau texte | Largeur |
| --- | --- | ---: | --- | ---: |
| `data/text/txt_menu.dtx/18261980/0` | `AlphaNum.` | `63 px` | `A/1` | `26 px` |
| `data/text/txt_menu.dtx/1823cf6d/0` | `Valider` | `45 px` | `OK` | `18 px` |

*(Attention : `data/text/txt_menu.dtx/1823cf6d/0` est partagé comme libellé générique `OK` / `Valider`, cohérent avec les boutons `OK` déjà présents dans l’interface.)*

## Éléments graphiques (hors `.dtx`)

- **`SPACE`**, **`BACK`** et les **4 cases grises** de la colonne de droite (`゛`, `゜`, `カナ`, `小字`) **ne sont pas des textes** dans les fichiers `.dtx`. Ils sont dessinés directement dans les ressources graphiques 2D du clavier et nécessitent une édition graphique (tuiles/textures) pour être traduits ou masqués.

## Empreintes

- ROM Alpha 137 : CRC32 `9EC0A808`, SHA-256 `030db6acc78cde1ecb5c00ce781ffa738d170cf76d61d9cca9a9e985d69da31f`.
- Patch `patches/bahamut-fr-alpha-137.xdelta` : `203 139` octets, SHA-256 `f42776b4ebd9f3aa920806b77c1c795cd5473789c45d74c888f41ab9d45371f0`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
