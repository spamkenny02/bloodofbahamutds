# Alpha 88 · Matériaux de Gigant

Le manifeste ajoute 26 champs indexés et conserve sans modification les 2257 entrées précédentes. Total : 2283 entrées, soit 2168 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f79312/0 | Âme de Gigant |
| data/text/txt_item.dtx/17f79312/1 | Le cristal de vie de Gigant. Il / sent la terre. |
| data/text/txt_item.dtx/17f7931c/0 | Œil de Gigant |
| data/text/txt_item.dtx/17f7931c/1 | Un minerai lumineux prélevé / dans l’œil de Gigant. |
| data/text/txt_item.dtx/17f79326/0 | Bouche de Gigant |
| data/text/txt_item.dtx/17f79326/1 | Une roche arrachée au / pourtour de la bouche de / Gigant. |
| data/text/txt_item.dtx/17f79330/0 | Bras droit de Gigant |
| data/text/txt_item.dtx/17f79330/1 | Le bras droit de Gigant, / capable d’ébranler le / purgatoire. |
| data/text/txt_item.dtx/17f7933a/0 | Main droite de Gigant |
| data/text/txt_item.dtx/17f7933a/1 | Une poudre prélevée sur son / poing, aux grains fins et / humides. |
| data/text/txt_item.dtx/17f79344/0 | Genou de Gigant |
| data/text/txt_item.dtx/17f79344/1 | Une poudre prélevée sur son / genou, aux grains grossiers et / secs. |
| data/text/txt_item.dtx/17f7934e/0 | Poumon droit de Gigant |
| data/text/txt_item.dtx/17f7934e/1 | Un bloc de roche du torse de / Gigant, ébréché sur le bord / gauche. |
| data/text/txt_item.dtx/17f79358/0 | Poumon gauche de Gigant |
| data/text/txt_item.dtx/17f79358/1 | Un bloc de roche du torse de / Gigant, ébréché sur le bord / droit. |
| data/text/txt_item.dtx/17f79362/0 | Taille de Gigant |
| data/text/txt_item.dtx/17f79362/1 | Un grand fragment de roche / couvert d’une épaisse mousse. |
| data/text/txt_item.dtx/17f7936c/0 | Peau de Gigant |
| data/text/txt_item.dtx/17f7936c/1 | Une fine couche de la peau / de Gigant. Légère et solide. |
| data/text/txt_item.dtx/17f79376/0 | Carapace de Gigant |
| data/text/txt_item.dtx/17f79376/1 | La dure carapace qui couvre / Gigant. Elle est assez lourde. |
| data/text/txt_item.dtx/17f79380/0 | Armure de Gigant |
| data/text/txt_item.dtx/17f79380/1 | Un blindage solide qui résiste / même aux assauts furieux des / géants. |
| data/text/txt_item.dtx/17f7938a/0 | Cendres de Gigant |
| data/text/txt_item.dtx/17f7938a/1 | Une coque calcinée qui s’est / détachée de Gigant. |

## Vérifications

Le test check_release.py 88 compare les 2283 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `E896EDCF`, SHA-256 `382a5448d0a1e3c1ae366c0f9da58c0a8a27d74b9e86668e41bfb4b61388843e`.
- Patch de 56902 octets, SHA-256 `e0ca96720aa4102ff50fa62ea5ecea2c9edfb27e3adb87a22c094b558602a8e0`.

Manifeste translations/alpha-88.json et rapport reports/build-alpha-88.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
