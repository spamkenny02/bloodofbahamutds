# Alpha 57 · Titres de chasse et de combat I

Le manifeste ajoute 20 champs indexés et conserve sans modification les 1537 entrées précédentes. Total : 1557 entrées, soit 1442 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_honor.dtx/18427d32/0 | Dresseur impitoyable |
| data/text/txt_honor.dtx/18427d32/1 | Premier pas du dresseur qui / apprivoise Vanargand, le loup / obscur qui refuse de plier / devant les dieux. |
| data/text/txt_honor.dtx/18427d3c/0 | Élégant dompteur |
| data/text/txt_honor.dtx/18427d3c/1 | Tu commences à deviner / l’humeur de Vanargand à son / museau sous la lune et au / lustre de sa queue ! |
| data/text/txt_honor.dtx/18427d46/0 | Celui qui fait asseoir un dieu |
| data/text/txt_honor.dtx/18427d46/1 | Assis, couché : un jeu ! Tu / as apprivoisé Vanargand, le / loup de la nuit. Un véritable / dieu du dressage ! |
| data/text/txt_honor.dtx/18427d96/0 | Inquisiteur démoniaque |
| data/text/txt_honor.dtx/18427d96/1 | Titre donné au juge des dieux / qui chasse Belzébuth, le / démon des brumes aux fumées / empoisonnées. |
| data/text/txt_honor.dtx/18427da0/0 | Saint archevêque |
| data/text/txt_honor.dtx/18427da0/1 | Marque du rang dirigeant / parmi les inquisiteurs qui / rendent leur jugement sur le / démon Belzébuth. |
| data/text/txt_honor.dtx/18427daa/0 | Cardinal hérétique |
| data/text/txt_honor.dtx/18427daa/1 | Parmi les grands inquisiteurs, / une élite combat les géants. / Le plus haut juge impose aux / dieux la force des armes ! |
| data/text/txt_honor.dtx/18427dfa/0 | Ninja de l’ombre Yasha |
| data/text/txt_honor.dtx/18427dfa/1 | Nom d’un assassin d’un clan / jadis fidèle à Durga, mais qui / finit, ironiquement, par / s’opposer à sa reine. |
| data/text/txt_honor.dtx/18427e04/0 | Assassin obscur Yasha |
| data/text/txt_honor.dtx/18427e04/1 | Nom d’un assassin supérieur / qui, vêtu de noir, frappait / ses ennemis de dos depuis / l’ombre de la nuit. |
| data/text/txt_honor.dtx/18427e0e/0 | Bishamon de Yasha |
| data/text/txt_honor.dtx/18427e0e/1 | Nom du plus fort assassin qui / visait la tête de Durga tout / en étant l’un de ses amants. |
| data/text/txt_honor.dtx/18427e5e/0 | Conquérant du nouveau / monde |
| data/text/txt_honor.dtx/18427e5e/1 | Titre d’un héros courageux / qui affronte les dragons / divins autrefois scellés par le / dieu géant Bahamut. |

## Vérifications

Le test check_release.py 57 compare les 1557 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `7EA731DE`, SHA-256 `8d00809d0301d597b4c7810d39ff066c3c9906348e8d43aa426d060baba80fbb`.
- Patch de 36104 octets, SHA-256 `cb03d172c29c791991e1b96a9706b84ebd8a44630a7ef9057a062c1cd58b51d2`.

Manifeste translations/alpha-57.json et rapport reports/build-alpha-57.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
