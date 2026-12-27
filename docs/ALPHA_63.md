# Alpha 63 · Chroniques et systèmes du guide

Le manifeste ajoute 11 champs indexés et conserve sans modification les 1679 entrées précédentes. Total : 1690 entrées, soit 1575 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les objets, six pour les nouvelles pages du guide, conformément au budget de lignes observé dans les sources de ces pages. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_tutorial.dtx/18ad238a/1 | Altair naquit de la force / vitale de Bahamut. Jadis / fertile et paisible, le monde / fut frappé par le Jour de la / Fin. |
| data/text/txt_tutorial.dtx/18ad2394/1 | Après la submersion des / terres, les géants / apparurent. Les survivants / les vainquirent et bâtirent / leurs royaumes sur leur dos / endormi. |
| data/text/txt_tutorial.dtx/18ad239e/1 | Les géants étaient dieux et / patries depuis des âges. / Parfois ils se réveillaient : / soif de guerre ou punition ? / Nul ne le sait. |
| data/text/txt_tutorial.dtx/18ad23a8/1 | Tous les mille ans revenait la / guerre des géants. Pour les / rendormir, les peuples / suivaient les invocateurs, / voués à ce combat. |
| data/text/txt_tutorial.dtx/18ad23b2/1 | L’invocation transforme son / porteur grâce à une âme de / monstre. Ce don inné fut / persécuté. Seul <FF53><FF30><FF30><FF30><FF30><FF30><FF30> de Gigant le pratique encore. |
| data/text/txt_tutorial.dtx/18ad23bc/1 | Chassés de chez eux par les / géants, les peuples errent sur / les terres mortes sous les / nuages. Rongés par le miasme, / ils attendent un héros. |
| data/text/txt_tutorial.dtx/18ad23c6/1 | Altair cache des secrets / même à ses habitants. Les / combats et les <FF16>récits des / missions libres<FF1F> révèlent peu à / peu ces mystères. |
| data/text/txt_tutorial.dtx/18ad24fc/1 | <FF16>Canon à répétition<FF1F> : dix tirs / perçants. <FF16>Canon aveuglant<FF1F> : / attire le géant. <FF16>Canons / élémentaires<FF1F> : dégâts spéciaux / et altérations. |
| data/text/txt_tutorial.dtx/18ad2506/1 | Le temps et les dégâts reçus / fixent le <FF16>rang de réussite<FF1F> : / S, A, B, C ou D. Un bon / rang ajoute un bonus à / l’expérience gagnée. |
| data/text/txt_tutorial.dtx/18ad2510/1 | <FF16>Un père et son fils, dragons / Salamandres<FF1F>, tiennent une / synthèserie sur un chemin en / ruine. La guerre promet / fortune… mais les clients se / font rares. |
| data/text/txt_tutorial.dtx/18ad251a/1 | Posséder un <FF16>matériau clé<FF1F> / ajoute une recette. Après / une trouvaille, consulte la / liste : le marchand te / regarde déjà avec espoir ! |

## Vérifications

Le test check_release.py 63 compare les 1690 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `D03C5390`, SHA-256 `d48b6baf0a0cf46fc78700fecefc23636eda24651bed599f743b98207f614262`.
- Patch de 41778 octets, SHA-256 `96d1d44a60e774092864b7094a8992334248137fafb1c0366c7f19263b1bd2c9`.

Manifeste translations/alpha-63.json et rapport reports/build-alpha-63.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
