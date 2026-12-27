# Alpha 62 · Bâtons avancés et premières haches

Le manifeste ajoute 34 champs indexés et conserve sans modification les 1645 entrées précédentes. Total : 1679 entrées, soit 1564 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les objets, six pour les nouvelles pages du guide, conformément au budget de lignes observé dans les sources de ces pages. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f61226/0 | Goutte écarlate de Shakra |
| data/text/txt_item.dtx/17f61226/1 | Un bâton sacré béni par la / flamme sainte qui ravive / l’espoir. |
| data/text/txt_item.dtx/17f61230/0 | Lævateinn |
| data/text/txt_item.dtx/17f61230/1 | Un bâton sacré béni par un / chant de glace qui guide les / égarés. |
| data/text/txt_item.dtx/17f6123a/0 | Yggdrasil |
| data/text/txt_item.dtx/17f6123a/1 | Un bâton sacré béni par / l’éclair qui illumine l’avenir. |
| data/text/txt_item.dtx/17f61244/0 | Nirvana |
| data/text/txt_item.dtx/17f61244/1 | Un bâton sacré béni par les / ténèbres qui apportent la fin / du monde. |
| data/text/txt_item.dtx/17f6121c/0 | Bâton d’Izanami |
| data/text/txt_item.dtx/17f6121c/1 | Un bâton sacré ayant reçu / la bénédiction des terres / antiques. |
| data/text/txt_item.dtx/17f6124e/0 | Chat tigré V |
| data/text/txt_item.dtx/17f6124e/1 | Un bâton légendaire scellé au / plus profond de la mer de / nuages. |
| data/text/txt_item.dtx/17f61442/0 | Hache de guerre |
| data/text/txt_item.dtx/17f61442/1 | Une hache de fer d’Ifrit, / apparemment gardée en / souvenir d’un subordonné. |
| data/text/txt_item.dtx/17f6153c/0 | Hache de géant |
| data/text/txt_item.dtx/17f6153c/1 | Une hache de pierre / assemblée avec des éclats / d’armure dure de géant. |
| data/text/txt_item.dtx/17f61456/0 | Hache de la brigade glacée |
| data/text/txt_item.dtx/17f61456/1 | Une hache de fer glacée pour / les soldats d’Ifrit peu / résistants au froid. |
| data/text/txt_item.dtx/17f614d8/0 | Marteau d’or |
| data/text/txt_item.dtx/17f614d8/1 | Une masse de fer dorée, / symbole du courage d’un / soldat. |
| data/text/txt_item.dtx/17f614ec/0 | Neptune |
| data/text/txt_item.dtx/17f614ec/1 | Une masse de fer glacée / teinte en bleu, symbole d’un / soldat avisé. |
| data/text/txt_item.dtx/17f61460/0 | Hache de la brigade foudre |
| data/text/txt_item.dtx/17f61460/1 | Une hache de fer électrique / développée pour les soldats / de la brigade de foudre. |
| data/text/txt_item.dtx/17f6155a/0 | Mjöllnir |
| data/text/txt_item.dtx/17f6155a/1 | Une hache de minerai violet / chargée d’électricité après / avoir reçu la foudre. |
| data/text/txt_item.dtx/17f61474/0 | Tomahawk |
| data/text/txt_item.dtx/17f61474/1 | Une hache d’acier dont la / lame permet aussi des / attaques fracassantes. |
| data/text/txt_item.dtx/17f61546/0 | Protubérance |
| data/text/txt_item.dtx/17f61546/1 | Une hache de pierre devenue / rouge vif sous une chaleur / intense. |
| data/text/txt_item.dtx/17f6144c/0 | Hache de la brigade ardente |
| data/text/txt_item.dtx/17f6144c/1 | Une hache de fer de feu / pour les soldats subalternes / de la brigade ardente d’Ifrit. |
| data/text/txt_item.dtx/17f6150a/0 | Étoile du matin |
| data/text/txt_item.dtx/17f6150a/1 | Une hache sinistre qui juge / les criminels ayant enfreint la / loi militaire. |

## Vérifications

Le test check_release.py 62 compare les 1679 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `88333B70`, SHA-256 `dc1bbd8263f4ac85538fef0e553aa0de4781d0f3a997a0aa449bd5fd5ad768fa`.
- Patch de 40823 octets, SHA-256 `92438febb12997f69f2e7602d873353dc6c266f953ccc4e377bd8342180acd9d`.

Manifeste translations/alpha-62.json et rapport reports/build-alpha-62.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
