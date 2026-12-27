# Alpha 56 · Premiers bâtons II

Le manifeste ajoute 28 champs indexés et conserve sans modification les 1509 entrées précédentes. Total : 1537 entrées, soit 1422 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61154/0 | Garde de princesse |
| data/text/txt_item.dtx/17f61154/1 | Un bâton à joyau rose dont / les ornements élégants font / battre le cœur. |
| data/text/txt_item.dtx/17f61168/0 | Neige d’été |
| data/text/txt_item.dtx/17f61168/1 | Un bâton à joyau glacé dont / le style frais inspire / confiance. |
| data/text/txt_item.dtx/17f61096/0 | Soleil de grâce |
| data/text/txt_item.dtx/17f61096/1 | Un bâton magique de feu / aussi gracieux que le soleil. |
| data/text/txt_item.dtx/17f6115e/0 | Bâton de l’oiseau rouge |
| data/text/txt_item.dtx/17f6115e/1 | Un bâton à joyau de feu qui / déborde de courage et de / vitalité. |
| data/text/txt_item.dtx/17f610fa/0 | Hokage |
| data/text/txt_item.dtx/17f610fa/1 | Un bâton de guerrier fait / d’une colonne de fer gravée / de vers de feu. |
| data/text/txt_item.dtx/17f61104/0 | Bâton du chant spirituel |
| data/text/txt_item.dtx/17f61104/1 | Un bâton d’érudit fait d’un / pilier de glace gravé de vers / glacés. |
| data/text/txt_item.dtx/17f610aa/0 | Bâton prismatique |
| data/text/txt_item.dtx/17f610aa/1 | Un bâton de foudre orné d’un / joyau de cristal violet. |
| data/text/txt_item.dtx/17f61118/0 | Bâton du sorcier noir |
| data/text/txt_item.dtx/17f61118/1 | Un bâton de sorcier fait d’un / croc de bête gravé de vers / obscurs. |
| data/text/txt_item.dtx/17f610f0/0 | Bâton du sage |
| data/text/txt_item.dtx/17f610f0/1 | Un bâton de sage en chêne, / gravé de paroles de prière. |
| data/text/txt_item.dtx/17f6110e/0 | Bâton de Tsukuyomi |
| data/text/txt_item.dtx/17f6110e/1 | Un bâton de philosophe en / céramique, gravé de vers de / foudre. |
| data/text/txt_item.dtx/17f6117c/0 | Bâton des morts |
| data/text/txt_item.dtx/17f6117c/1 | Un bâton à joyau obscur / dont les tons sobres apaisent / l’esprit. |
| data/text/txt_item.dtx/17f611f4/0 | Bâton de Prométhée |
| data/text/txt_item.dtx/17f611f4/1 | Le bâton d’un démon d’un / autre monde qui calcina la / terre. |
| data/text/txt_item.dtx/17f6119a/0 | Lune bleue |
| data/text/txt_item.dtx/17f6119a/1 | Un sceptre fleuri orné de / pétales de fleurs des neiges. |
| data/text/txt_item.dtx/17f610b4/0 | Sceptre de poussière d’étoile |
| data/text/txt_item.dtx/17f610b4/1 | Un bâton magique supérieur / parsemé de cristaux magiques. |

## Vérifications

Le test check_release.py 56 compare les 1537 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `18DC99DE`, SHA-256 `6e447d1ad8cc52950f85ec81c16e1194585dfb545d870ee09cb50676259527f7`.
- Patch de 35196 octets, SHA-256 `021715eb8c05aec8a0a1b888210393bef7e4fac99ebcd61d08b0286c1c1ae7b3`.

Manifeste translations/alpha-56.json et rapport reports/build-alpha-56.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
