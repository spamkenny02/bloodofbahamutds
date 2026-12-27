# Alpha 93 · Matériaux de Gilgamesh II

Le manifeste ajoute 18 champs indexés et conserve sans modification les 2367 entrées précédentes. Total : 2385 entrées, soit 2270 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f79f2e/0 | Nef de Gilgamesh |
| data/text/txt_item.dtx/17f79f2e/1 | Un fragment de mur du lieu / d’exil, d’où semblent venir des / lamentations. |
| data/text/txt_item.dtx/17f79f38/0 | Poitrine de Gilgamesh |
| data/text/txt_item.dtx/17f79f38/1 | Une poudre qui volerait l’âme / de ceux qui l’inhalent. |
| data/text/txt_item.dtx/17f79f42/0 | Dos de Gilgamesh |
| data/text/txt_item.dtx/17f79f42/1 | Un minerai qu’on ne peut / extraire que lorsque le visage / du dos dort. |
| data/text/txt_item.dtx/17f79f4c/0 | Corne de Gilgamesh |
| data/text/txt_item.dtx/17f79f4c/1 | Une corne de casque aux / ornements délicats. |
| data/text/txt_item.dtx/17f79f56/0 | Canon de Gilgamesh |
| data/text/txt_item.dtx/17f79f56/1 | Le canon du gardien, qui / poursuivrait sa cible partout. |
| data/text/txt_item.dtx/17f79f60/0 | Peau de Gilgamesh |
| data/text/txt_item.dtx/17f79f60/1 | La peau intacte du gardien. / Elle est élastique. |
| data/text/txt_item.dtx/17f79f6a/0 | Carapace de Gilgamesh |
| data/text/txt_item.dtx/17f79f6a/1 | Un blindage en plusieurs / pièces qui couvre la main du / gardien. |
| data/text/txt_item.dtx/17f79f74/0 | Armure de Gilgamesh |
| data/text/txt_item.dtx/17f79f74/1 | L’armure du gardien, imitée / par de nombreux armuriers. |
| data/text/txt_item.dtx/17f79f7e/0 | Cendres de Gilgamesh |
| data/text/txt_item.dtx/17f79f7e/1 | De la rouille brûlée tombée / des sabres de Gilgamesh. |

## Vérifications

Le test check_release.py 93 compare les 2385 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `BC2252D3`, SHA-256 `bb87ee6a3ec0811c924005f8d3e36ac824c2be92767351bf3e3fd85f4a4ad188`.
- Patch de 59296 octets, SHA-256 `ebb400839e24fba7a2eb3941e86fd37c14b5024efcb421eb68b7426bc76e022a`.

Manifeste translations/alpha-93.json et rapport reports/build-alpha-93.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
