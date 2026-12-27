# Alpha 108 · Matériaux de Gilgamesh ultime

Le manifeste ajoute 30 champs indexés et conserve sans modification les 2687 entrées précédentes. Total : 2717 entrées, soit 2602 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7ecea/0 | Âme de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ecea/1 | Le cristal de l’âme scellée de / Gilgamesh ultime. |
| data/text/txt_item.dtx/17f7ecf4/0 | Œil de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ecf4/1 | L’œil de Gilgamesh ultime, / habité par une malédiction / mortelle. |
| data/text/txt_item.dtx/17f7ecfe/0 | Yeux comp. de Gilgamesh U |
| data/text/txt_item.dtx/17f7ecfe/1 | Des yeux composés terrifiants / qui égareraient vers la mort / ceux qui les voient. |
| data/text/txt_item.dtx/17f7ed08/0 | Main de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ed08/1 | Un bloc de roche hérissé / d’échardes impossibles à / retirer une fois plantées. |
| data/text/txt_item.dtx/17f7ed12/0 | Nodachi de Gilgamesh U |
| data/text/txt_item.dtx/17f7ed12/1 | Un sabre massif qui endormit / le géant aux bras puissants. |
| data/text/txt_item.dtx/17f7ed1c/0 | Grand sabre de Gilgamesh U |
| data/text/txt_item.dtx/17f7ed1c/1 | Un vaillant sabre qui / transperça la poitrine du dieu / des géants. |
| data/text/txt_item.dtx/17f7ed26/0 | Sabre de feu de Gilgamesh U |
| data/text/txt_item.dtx/17f7ed26/1 | Un sabre aux flammes / intenses qui apaisa le démon / brûlant. |
| data/text/txt_item.dtx/17f7ed30/0 | Sabre de gel de Gilgamesh U |
| data/text/txt_item.dtx/17f7ed30/1 | Un sabre au froid extrême / qui soumit la reine des neiges. |
| data/text/txt_item.dtx/17f7ed3a/0 | Sabre de foudre Gilgamesh U |
| data/text/txt_item.dtx/17f7ed3a/1 | Un sabre de foudre violente / qui fendit le loup d’argent / véloce. |
| data/text/txt_item.dtx/17f7ed44/0 | Sabre noir de Gilgamesh U |
| data/text/txt_item.dtx/17f7ed44/1 | Un sabre de lamentation qui / tua le cœur du gardien. |
| data/text/txt_item.dtx/17f7ed4e/0 | Nef de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ed4e/1 | Un fragment de dalle gravée / des crimes des exilés. |
| data/text/txt_item.dtx/17f7ed58/0 | Poitrine de Gilgamesh U |
| data/text/txt_item.dtx/17f7ed58/1 | La poudre du joyau de sa / poitrine. L’inhaler rend / profondément triste. |
| data/text/txt_item.dtx/17f7ed62/0 | Dos de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ed62/1 | Un acier sale dont les taches / évoquent un visage humain. |
| data/text/txt_item.dtx/17f7ed6c/0 | Corne de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ed6c/1 | La corne de la bête aux / sabres ultime, qui tient les / géants ordinaires à distance. |
| data/text/txt_item.dtx/17f7ed76/0 | Canon de Gilgamesh ultime |
| data/text/txt_item.dtx/17f7ed76/1 | Un canon qui toucherait à / coup sûr la proie qu’il vise. |

## Vérifications

Le test check_release.py 108 compare les 2717 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `B8F0496A`, SHA-256 `690f7ae03a46dbc1b0c877632f9fe7aae64741f02c3c29cc25d0b8d03fcb2822`.
- Patch de 66964 octets, SHA-256 `8d1bfeae70caa1a072a7d99183cfb0ad9f8a7e02d46763d1c13bca720a419cb9`.

Manifeste translations/alpha-108.json et rapport reports/build-alpha-108.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
