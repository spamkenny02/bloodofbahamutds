# Alpha 90 · Matériaux d’Ifrit I

Le manifeste ajoute 16 champs indexés et conserve sans modification les 2313 entrées précédentes. Total : 2329 entrées, soit 2214 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f79ae2/0 | Âme d’Ifrit |
| data/text/txt_item.dtx/17f79ae2/1 | Le cristal de flammes intenses / qui brûle dans la poitrine / d’Ifrit. |
| data/text/txt_item.dtx/17f79aec/0 | Œil d’Ifrit |
| data/text/txt_item.dtx/17f79aec/1 | L’œil de la bête de feu, où / couve une braise au plus / profond. |
| data/text/txt_item.dtx/17f79af6/0 | Cou d’Ifrit |
| data/text/txt_item.dtx/17f79af6/1 | Un fragment d’armure du / cou, couvert de suie. |
| data/text/txt_item.dtx/17f79b00/0 | Dos d’Ifrit |
| data/text/txt_item.dtx/17f79b00/1 | Un précieux minerai formé à / une température extrême. |
| data/text/txt_item.dtx/17f79b0a/0 | Bras droit d’Ifrit |
| data/text/txt_item.dtx/17f79b0a/1 | Le bras droit de la bête de / feu, aux griffes qui déchirent / même l’acier. |
| data/text/txt_item.dtx/17f79b14/0 | Bras gauche d’Ifrit |
| data/text/txt_item.dtx/17f79b14/1 | Le bras gauche de la bête de / feu, qui réduit en cendres au / moindre contact. |
| data/text/txt_item.dtx/17f79b1e/0 | Nuque d’Ifrit |
| data/text/txt_item.dtx/17f79b1e/1 | Du sable des terres d’Ifrit. Il / chauffe quand on le frotte. |
| data/text/txt_item.dtx/17f79b28/0 | Genou d’Ifrit |
| data/text/txt_item.dtx/17f79b28/1 | Une poudre blanche et / brillante grattée sur le genou / d’Ifrit. |

## Vérifications

Le test check_release.py 90 compare les 2329 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `930C7475`, SHA-256 `72a4b65eeff0cc8b0dd79d8ad5fff5f55fabb700deb7d142ac2cdb7992bcec56`.
- Patch de 57964 octets, SHA-256 `2ee30e9286bd1944ba3d099e0eb9ff494b32fe93ecc358580553bbcd17cd1841`.

Manifeste translations/alpha-90.json et rapport reports/build-alpha-90.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
