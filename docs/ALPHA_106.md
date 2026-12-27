# Alpha 106 · Matériaux de Fenrir ultime

Le manifeste ajoute 22 champs indexés et conserve sans modification les 2637 entrées précédentes. Total : 2659 entrées, soit 2544 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7e51a/0 | Âme de Fenrir ultime |
| data/text/txt_item.dtx/17f7e51a/1 | Le cristal de l’âme scellée de / Fenrir ultime. |
| data/text/txt_item.dtx/17f7e524/0 | Œil de Fenrir ultime |
| data/text/txt_item.dtx/17f7e524/1 | L’œil de la bête de foudre / ultime, où brille un éclair au / plus profond. |
| data/text/txt_item.dtx/17f7e52e/0 | Langue de Fenrir ultime |
| data/text/txt_item.dtx/17f7e52e/1 | La langue de Fenrir ultime, / complètement desséchée. |
| data/text/txt_item.dtx/17f7e538/0 | Front de Fenrir ultime |
| data/text/txt_item.dtx/17f7e538/1 | Un éclat de minerai jaune qui / se décharge lorsqu’on le brise. |
| data/text/txt_item.dtx/17f7e542/0 | Corne D de Fenrir ultime |
| data/text/txt_item.dtx/17f7e542/1 | Une corne chargée / d’électricité, dont la poudre / sert de remontant. |
| data/text/txt_item.dtx/17f7e54c/0 | Corne G de Fenrir ultime |
| data/text/txt_item.dtx/17f7e54c/1 | Une jeune corne tendre et / facile à travailler. |
| data/text/txt_item.dtx/17f7e556/0 | Patte av. D de Fenrir ultime |
| data/text/txt_item.dtx/17f7e556/1 | Un joyau extrêmement dur, / dont les objets façonnés se / vendent très cher. |
| data/text/txt_item.dtx/17f7e560/0 | Patte av. G de Fenrir ultime |
| data/text/txt_item.dtx/17f7e560/1 | Un bloc de roche noir et / tendre, transformé en / instruments d’écriture. |
| data/text/txt_item.dtx/17f7e56a/0 | Pattes arr. de Fenrir ultime |
| data/text/txt_item.dtx/17f7e56a/1 | Une poudre blanche qui / noircit à la lumière du soleil. |
| data/text/txt_item.dtx/17f7e574/0 | Genou de Fenrir ultime |
| data/text/txt_item.dtx/17f7e574/1 | Un fragment de roche / blanche comme la porcelaine, / gravé d’anciens caractères. |
| data/text/txt_item.dtx/17f7e57e/0 | Queue de Fenrir ultime |
| data/text/txt_item.dtx/17f7e57e/1 | La queue de Fenrir ultime, à / l’éclat raffiné. |

## Vérifications

Le test check_release.py 106 compare les 2659 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `949E1577`, SHA-256 `a82c9342f79f185546ec5694772ef4623c8b3826e5f835877c14b13608c77775`.
- Patch de 65548 octets, SHA-256 `b6d0dd78948bc05545e8378a6e0808083b95e342a5f372974fa8c4c535dea5e1`.

Manifeste translations/alpha-106.json et rapport reports/build-alpha-106.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
