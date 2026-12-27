# Alpha 98 · Matériaux de Gladion II

Le manifeste ajoute 18 champs indexés et conserve sans modification les 2465 entrées précédentes. Total : 2483 entrées, soit 2368 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7ba7c/0 | Peau de Gladion |
| data/text/txt_item.dtx/17f7ba7c/1 | Une peau argileuse gorgée / d’humidité. |
| data/text/txt_item.dtx/17f7ba86/0 | Carapace de Gladion |
| data/text/txt_item.dtx/17f7ba86/1 | Une solide carapace / enchevêtrée de racines / végétales. |
| data/text/txt_item.dtx/17f7ba90/0 | Armure de Gladion |
| data/text/txt_item.dtx/17f7ba90/1 | Une lourde armure de roche / où est gravée l’histoire du / géant. |
| data/text/txt_item.dtx/17f7ba9a/0 | Cendres de Gladion |
| data/text/txt_item.dtx/17f7ba9a/1 | Des débris rocheux du géant, / à l’odeur de brûlé. |
| data/text/txt_item.dtx/17f7baa4/0 | Corne de Gladion |
| data/text/txt_item.dtx/17f7baa4/1 | Une corne de tête légère, / percée de petits trous. |
| data/text/txt_item.dtx/17f7baae/0 | Bracelet de Gladion |
| data/text/txt_item.dtx/17f7baae/1 | Une protection annulaire du / bras qui peut aussi servir / d’arme. |
| data/text/txt_item.dtx/17f7bab8/0 | Bras gauche de Gladion |
| data/text/txt_item.dtx/17f7bab8/1 | Le bras gauche de la bête de / roche, plus développé et / puissant que le droit. |
| data/text/txt_item.dtx/17f7bac2/0 | Main gauche de Gladion |
| data/text/txt_item.dtx/17f7bac2/1 | Une motte de terre riche en / nutriments qu’on ne trouve / pas chez Gigant. |
| data/text/txt_item.dtx/17f7bacc/0 | Masque de Gladion |
| data/text/txt_item.dtx/17f7bacc/1 | Le masque de la bête de / roche, couvert de lierre vert. |

## Vérifications

Le test check_release.py 98 compare les 2483 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `A2FBC646`, SHA-256 `4a36c5d9401884b70c2749bdb19b962b28738ecbec7ff2f5c9d736fa21fdfc54`.
- Patch de 61576 octets, SHA-256 `c44c450a277449ddab6c936c2dfd1af1689e5c02f5988990d31e1109d3ecf9cf`.

Manifeste translations/alpha-98.json et rapport reports/build-alpha-98.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
