# Alpha 74 · Lances lourdes et trophées

Le manifeste ajoute 26 champs indexés et conserve sans modification les 1945 entrées précédentes. Total : 1971 entrées, soit 1856 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61d52/0 | Sirène |
| data/text/txt_item.dtx/17f61d52/1 | Une lance de fête qui chante / des prières de prospérité à la / gloire du dieu de glace. |
| data/text/txt_item.dtx/17f61d5c/0 | Prinz Eugen |
| data/text/txt_item.dtx/17f61d5c/1 | Une lance de fête dont la / danse célèbre le dieu de / foudre et les serments / sincères. |
| data/text/txt_item.dtx/17f61cda/0 | Obélisque |
| data/text/txt_item.dtx/17f61cda/1 | Une lourde lance d’acier qui / transperce le corps robuste / des géants. |
| data/text/txt_item.dtx/17f61d34/0 | Koumori, lance noire |
| data/text/txt_item.dtx/17f61d34/1 | Une lance de roche sombre / déterrée dans le cimetière / d’une terre d’exil. |
| data/text/txt_item.dtx/17f61d66/0 | Porte-ténèbres |
| data/text/txt_item.dtx/17f61d66/1 | Une lance de fête qui loue le / dieu des ténèbres et conte le / salut du péché originel. |
| data/text/txt_item.dtx/17f61d7a/0 | Alsvith |
| data/text/txt_item.dtx/17f61d7a/1 | Une lance de feu effilée qui / témoigne de la déroute du / dieu démon des flammes. |
| data/text/txt_item.dtx/17f61d8e/0 | Galatine |
| data/text/txt_item.dtx/17f61d8e/1 | Une lance de foudre effilée / qui témoigne de la capture du / loup de foudre véloce. |
| data/text/txt_item.dtx/17f61d70/0 | Buluc Chabtan |
| data/text/txt_item.dtx/17f61d70/1 | Une lance d’acier effilée qui / témoigne de la défaite du / géant de la terre. |
| data/text/txt_item.dtx/17f61d02/0 | Tête-de-serpent |
| data/text/txt_item.dtx/17f61d02/1 | Une lourde lance robuste qui / porte le nom d’un serpent / maléfique des ténèbres. |
| data/text/txt_item.dtx/17f61cee/0 | Schiltron |
| data/text/txt_item.dtx/17f61cee/1 | Une lourde lance brise-glace / imprégnée du souffle de / Shiva. |
| data/text/txt_item.dtx/17f61d84/0 | Marduk |
| data/text/txt_item.dtx/17f61d84/1 | Une lance de glace effilée / que la déesse des neiges / serra contre son cœur. |
| data/text/txt_item.dtx/17f61d98/0 | Tyrfing |
| data/text/txt_item.dtx/17f61d98/1 | Une lance de ténèbres effilée / que le gardien des ténèbres a / maudite. |
| data/text/txt_item.dtx/17f61cf8/0 | Javelot |
| data/text/txt_item.dtx/17f61cf8/1 | Une lourde lance aussi acérée / que les crocs de Fenrir. |

## Vérifications

Le test check_release.py 74 compare les 1971 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `A388AE2D`, SHA-256 `a84d0d8b740ac537a7b806af8855cf2dac7f0cdad7bb0ce979a250427175aa68`.
- Patch de 50288 octets, SHA-256 `751d64ee3a948169733c11301653a8a39d567de7c883b6ad7f13dcd27512917b`.

Manifeste translations/alpha-74.json et rapport reports/build-alpha-74.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
