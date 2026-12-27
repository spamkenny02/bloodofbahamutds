# Alpha 110 · Matériaux de Bahamut ultime

Le manifeste ajoute 24 champs indexés et conserve sans modification les 2739 entrées précédentes. Total : 2763 entrées, soit 2648 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7f8a2/0 | Âme de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8a2/1 | Le cristal de l’âme scellée de / Bahamut ultime. |
| data/text/txt_item.dtx/17f7f8ac/0 | Œil de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8ac/1 | L’œil du dieu, qui discerne / tout même lorsqu’il est fermé. |
| data/text/txt_item.dtx/17f7f8b6/0 | Poitrine de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8b6/1 | Un minerai qui renferme le / cœur perdu d’un invocateur. |
| data/text/txt_item.dtx/17f7f8c0/0 | Aile de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8c0/1 | La poudre d’un fragment / d’aile, dont naquit une / vouivre. |
| data/text/txt_item.dtx/17f7f8ca/0 | Dos de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8ca/1 | Un minerai gratté sur le dos / du dieu, qui porte les péchés / et leurs châtiments. |
| data/text/txt_item.dtx/17f7f8d4/0 | Bras D de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8d4/1 | Le bras droit du dieu, qui / régirait le climat du monde. |
| data/text/txt_item.dtx/17f7f8de/0 | Bras G de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8de/1 | Le bras gauche du dieu, qui / déplacerait le soleil et la / lune. |
| data/text/txt_item.dtx/17f7f8e8/0 | Genou de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8e8/1 | Le genou du dieu, qui / servirait à séparer les / continents. |
| data/text/txt_item.dtx/17f7f8f2/0 | Queue de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8f2/1 | La queue du dieu, qui soutient / son immense corps. |
| data/text/txt_item.dtx/17f7f8fc/0 | Corne de Bahamut ultime |
| data/text/txt_item.dtx/17f7f8fc/1 | La corne du dieu, qui aurait / jadis percé le soleil. |
| data/text/txt_item.dtx/17f7f906/0 | Forteresse de Bahamut U |
| data/text/txt_item.dtx/17f7f906/1 | Une forteresse où les / invocateurs auraient vécu, / selon la légende. |
| data/text/txt_item.dtx/17f7f924/0 | Armure de Bahamut ultime |
| data/text/txt_item.dtx/17f7f924/1 | Un blindage qui couvre le / corps imprenable du dieu. |

## Vérifications

Le test check_release.py 110 compare les 2763 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `5140DDFA`, SHA-256 `92ccf932487c7d33f04b18dc46d04e331f87a00ca0b1abbfbf71e2667a1fbf82`.
- Patch de 67879 octets, SHA-256 `f5f55e6e39303ce603aa55a2e751f89a303d11ae6273c32ddeb7216290f8e5d0`.

Manifeste translations/alpha-110.json et rapport reports/build-alpha-110.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 110 reste une traduction partielle de 2 763 champs. Le catalogue compte 2 397 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
