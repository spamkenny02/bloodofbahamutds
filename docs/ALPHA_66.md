# Alpha 66 · Haches et marteaux II

Le manifeste ajoute 32 champs indexés et conserve sans modification les 1711 entrées précédentes. Total : 1743 entrées, soit 1628 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f614a6/0 | Peloton |
| data/text/txt_item.dtx/17f614a6/1 | Une puissante massue capable / de broyer une division / entière. |
| data/text/txt_item.dtx/17f614f6/0 | Marteau ogre |
| data/text/txt_item.dtx/17f614f6/1 | Un marteau de foudre / mauve, symbole d’un soldat / agile. |
| data/text/txt_item.dtx/17f61532/0 | Massue de l’ogre noir |
| data/text/txt_item.dtx/17f61532/1 | Une hache funeste des / ténèbres, qui cache la face / sombre de la paix. |
| data/text/txt_item.dtx/17f61514/0 | Massue de l’ogre rouge |
| data/text/txt_item.dtx/17f61514/1 | Une hache de feu funeste, / lasse des derniers cris des / prisonniers. |
| data/text/txt_item.dtx/17f61492/0 | Tomahawk des tempêtes |
| data/text/txt_item.dtx/17f61492/1 | Une hache d’acier qui / tranche et électrocute ses / ennemis. |
| data/text/txt_item.dtx/17f61528/0 | Massue croc-de-loup |
| data/text/txt_item.dtx/17f61528/1 | Une hache de foudre funeste / dont les coups portent les / tourments de la guerre. |
| data/text/txt_item.dtx/17f614c4/0 | Gargantès |
| data/text/txt_item.dtx/17f614c4/1 | Une massue d’orage qui / emporte les ennemis avec leur / caserne. |
| data/text/txt_item.dtx/17f6156e/0 | Hallebarde |
| data/text/txt_item.dtx/17f6156e/1 | Un lourd marteau d’acier que / seul un général ogre peut / manier. |
| data/text/txt_item.dtx/17f614e2/0 | Marteau cramoisi |
| data/text/txt_item.dtx/17f614e2/1 | Un marteau de feu écarlate, / symbole d’un soldat puissant. |
| data/text/txt_item.dtx/17f6147e/0 | Tomahawk de flammes |
| data/text/txt_item.dtx/17f6147e/1 | Une hache d’acier qui brûle / tout en semant la / destruction. |
| data/text/txt_item.dtx/17f6146a/0 | Hache des troupes noires |
| data/text/txt_item.dtx/17f6146a/1 | Une hache de fer des forces / spéciales, renforcée par les / ténèbres. |
| data/text/txt_item.dtx/17f61550/0 | Siegfried |
| data/text/txt_item.dtx/17f61550/1 | Une hache de pierre taillée / dans la glace, à l’éclat / bleuté. |
| data/text/txt_item.dtx/17f615d2/0 | Francisque |
| data/text/txt_item.dtx/17f615d2/1 | La hache d’un général qui / marche vers les confins du / monde. |
| data/text/txt_item.dtx/17f6158c/0 | Celtis |
| data/text/txt_item.dtx/17f6158c/1 | Un lourd marteau de foudre / réservé aux généraux les plus / vaillants. |
| data/text/txt_item.dtx/17f614b0/0 | Volcan |
| data/text/txt_item.dtx/17f614b0/1 | Une massue aux flammes / intenses, capable de consumer / un régiment. |
| data/text/txt_item.dtx/17f615a0/0 | Marteau couineur |
| data/text/txt_item.dtx/17f615a0/1 | Un marteau mécanique dont / les bruits étranges / surprennent l’ennemi. |

## Vérifications

Le test check_release.py 66 compare les 1743 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `3D16DC18`, SHA-256 `f59c897020ef864b498dfc93ba46447e846e2204a64efa1fa6ce4c4335547303`.
- Patch de 44473 octets, SHA-256 `f239332e10f0ddf8cfa089095980d1a965d0e8fb3e3e51db84f5b7c50b5c0cfd`.

Manifeste translations/alpha-66.json et rapport reports/build-alpha-66.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
