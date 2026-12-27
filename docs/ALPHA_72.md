# Alpha 72 · Lances de chasse et tridents

Le manifeste ajoute 26 champs indexés et conserve sans modification les 1893 entrées précédentes. Total : 1919 entrées, soit 1804 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61c12/0 | Lance de Musca |
| data/text/txt_item.dtx/17f61c12/1 | Une lance de chasse habitée / par une passion secrète et / inébranlable. |
| data/text/txt_item.dtx/17f61c44/0 | Trident |
| data/text/txt_item.dtx/17f61c44/1 | Une solide lance à trois / pointes forgée dans l’acier. |
| data/text/txt_item.dtx/17f61c26/0 | Lance de glace |
| data/text/txt_item.dtx/17f61c26/1 | Une lance de chasse de glace / traitée par un procédé de / refroidissement secret. |
| data/text/txt_item.dtx/17f61c30/0 | Lance de foudre |
| data/text/txt_item.dtx/17f61c30/1 | Une lance de chasse de / foudre qui peut aussi servir / de paratonnerre. |
| data/text/txt_item.dtx/17f61ca8/0 | Harpon |
| data/text/txt_item.dtx/17f61ca8/1 | Une lance d’arts martiaux / ceinte d’un tissu vert tressé / de lianes sombres. |
| data/text/txt_item.dtx/17f61c1c/0 | Lance de feu |
| data/text/txt_item.dtx/17f61c1c/1 | Une lance de chasse de feu à / la pointe affûtée, enduite / d’un élixir secret. |
| data/text/txt_item.dtx/17f61c76/0 | Lance de Tepes |
| data/text/txt_item.dtx/17f61c76/1 | Une lance d’acier à deux / pointes, à l’image des cornes / du géant manchot. |
| data/text/txt_item.dtx/17f61c3a/0 | Lance de l’ombre |
| data/text/txt_item.dtx/17f61c3a/1 | Une lance de chasse aux / ornements interdits qui / renforcent les ténèbres. |
| data/text/txt_item.dtx/17f61cb2/0 | Framée |
| data/text/txt_item.dtx/17f61cb2/1 | Une lance d’arts martiaux / ceinte d’un tissu rouge où / sont tissées des étincelles. |
| data/text/txt_item.dtx/17f61cbc/0 | Ahlspiess |
| data/text/txt_item.dtx/17f61cbc/1 | Une lance d’arts martiaux / ceinte d’un tissu bleu / saupoudré de neige fine. |
| data/text/txt_item.dtx/17f61c4e/0 | Tarentule |
| data/text/txt_item.dtx/17f61c4e/1 | Une lance à trois pointes / faite de carapaces de / scorpions de feu. |
| data/text/txt_item.dtx/17f61c62/0 | Fuscina |
| data/text/txt_item.dtx/17f61c62/1 | Une lance à trois pointes / ornée de plumes d’oiseaux / nichant dans les nuages / d’orage. |
| data/text/txt_item.dtx/17f61cc6/0 | Exécuteur |
| data/text/txt_item.dtx/17f61cc6/1 | Une lance d’arts martiaux / ceinte d’un tissu d’or parsemé / d’éclairs. |

## Vérifications

Le test check_release.py 72 compare les 1919 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `D9E55048`, SHA-256 `c8436bb9940a63724a7b5cd2c2c3ab914770b67405520e1be2c4c5e7262463a0`.
- Patch de 48930 octets, SHA-256 `96487a40f52b7e2f54667544ff84d5161d3028786be1a83bdacb212418388b32`.

Manifeste translations/alpha-72.json et rapport reports/build-alpha-72.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
