# Alpha 89 · Matériaux de Fenrir

Le manifeste ajoute 30 champs indexés et conserve sans modification les 2283 entrées précédentes. Total : 2313 entrées, soit 2198 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f796fa/0 | Âme de Fenrir |
| data/text/txt_item.dtx/17f796fa/1 | Le cristal du noble cœur qui / habite Fenrir. |
| data/text/txt_item.dtx/17f79704/0 | Œil de Fenrir |
| data/text/txt_item.dtx/17f79704/1 | L’œil du loup d’argent semble / une simple pierre, mais brille / sous la lune. |
| data/text/txt_item.dtx/17f7970e/0 | Langue de Fenrir |
| data/text/txt_item.dtx/17f7970e/1 | La langue du loup d’argent, / que personne n’aurait jamais / touchée. |
| data/text/txt_item.dtx/17f79718/0 | Front de Fenrir |
| data/text/txt_item.dtx/17f79718/1 | Une gemme chargée de magie / après mille nuits au clair de / lune. |
| data/text/txt_item.dtx/17f79722/0 | Corne droite de Fenrir |
| data/text/txt_item.dtx/17f79722/1 | La corne droite de la bête de / foudre, qui attire les nuages / d’orage. |
| data/text/txt_item.dtx/17f7972c/0 | Corne gauche de Fenrir |
| data/text/txt_item.dtx/17f7972c/1 | La corne gauche de la bête / de foudre, très chargée en / période de rut. |
| data/text/txt_item.dtx/17f79736/0 | Patte av. droite de Fenrir |
| data/text/txt_item.dtx/17f79736/1 | Un bloc de roche de sa patte / avant, taillé avec soin. |
| data/text/txt_item.dtx/17f79740/0 | Patte av. gauche de Fenrir |
| data/text/txt_item.dtx/17f79740/1 | Un bloc de roche de sa patte / avant, tombant en miettes. |
| data/text/txt_item.dtx/17f7974a/0 | Pattes arrière de Fenrir |
| data/text/txt_item.dtx/17f7974a/1 | Un cristal d’énergie qui lui / confère une grande mobilité. |
| data/text/txt_item.dtx/17f79754/0 | Genou de Fenrir |
| data/text/txt_item.dtx/17f79754/1 | Des cailloux prélevés sur le / genou de Fenrir. |
| data/text/txt_item.dtx/17f7975e/0 | Queue de Fenrir |
| data/text/txt_item.dtx/17f7975e/1 | La queue de Fenrir, douce et / agréable au toucher. |
| data/text/txt_item.dtx/17f79768/0 | Peau de Fenrir |
| data/text/txt_item.dtx/17f79768/1 | La peau des pattes arrière / de Fenrir. Très élastique. |
| data/text/txt_item.dtx/17f79772/0 | Carapace de Fenrir |
| data/text/txt_item.dtx/17f79772/1 | La carapace des pattes / avant de Fenrir. Elle reflète / la lune. |
| data/text/txt_item.dtx/17f7977c/0 | Armure de Fenrir |
| data/text/txt_item.dtx/17f7977c/1 | Une armure d’acier qui / protège la queue dont Fenrir / est si fier. |
| data/text/txt_item.dtx/17f79786/0 | Cendres de Fenrir |
| data/text/txt_item.dtx/17f79786/1 | Une coque brûlée par les / décharges électriques de / Fenrir. |

## Vérifications

Le test check_release.py 89 compare les 2313 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `6D4DC17C`, SHA-256 `2cbc7663fdb9d42267fe8db39d8c4dfdd79600db46560fd90d99fc64b90b4319`.
- Patch de 57619 octets, SHA-256 `b3753db41efe961e263b73d97a787e2af77fe07c2a12d1fb7020ef37d9b65d50`.

Manifeste translations/alpha-89.json et rapport reports/build-alpha-89.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
