# Alpha 133 — Écran Détails / MATERIALS et audit des noms d’objets

## Corrections appliquées (2 entrées)

| Entrée | Ancien texte | Largeur | Nouveau texte | Largeur |
| --- | --- | ---: | --- | ---: |
| `data/text/txt_menu.dtx/1823cfd6/0` | `Conditions d’obtention` | `140 px` | `Gain` | `27 px` |
| `data/text/txt_item.dtx/17f7933a/0` | `Main droite de Gigant` | `142 px` | `Main D. Gigant` | `97 px` |

## Diagnostic sur la ligne coupée (`Une poudre prélevée sur son`)

L’entrée `data/text/txt_item.dtx/17f7933a/1` est complète et tient sous 200 px :

```
Une poudre prélevée sur son
poing, aux grains fins et
humides.
```

Sur l’écran de récompenses **MATERIALS**, le bandeau sombre au bas de l’écran du haut n’affiche nativement qu’**une seule ligne**. Les sauts de ligne (`\n`) ne sont pas supprimés afin de préserver l’affichage multi-lignes de l’écran de détails complet (`768/772` descriptions d’objets font 2 à 4 lignes).

## Audit global `txt_item.dtx`

- `772` noms d’objets (`/0`) audités : **`335` dépassent le budget `120 px`** du cadre supérieur (listés dans [item-width-audit-alpha-133.json](../reports/item-width-audit-alpha-133.json)).
- `772` descriptions (`/1`) : `0` ligne > `200 px`.

## Empreintes

- ROM Alpha 133 : CRC32 `D3A5EFB3`, SHA-256 `2a0e29106797ed3a8881b3567709d50e849f26bcefafb393e1e02a3860f7636d`.
- Patch `patches/bahamut-fr-alpha-133.xdelta` : `203 115` octets, SHA-256 `0875c24d948967f75e723e581d9b85a84c0561dcdb8306de4812574ecd1fcedf`.
- Réapplication `xdelta3 -d` sur `jp.nds` : identique octet pour octet.
