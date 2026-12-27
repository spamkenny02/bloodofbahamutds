# Alpha 61 · Bâtons avancés I

Le manifeste ajoute 36 champs indexés et conserve sans modification les 1609 entrées précédentes. Total : 1645 entrées, soit 1530 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les objets, six pour les nouvelles pages du guide, conformément au budget de lignes observé dans les sources de ces pages. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f611fe/0 | Bâton de Chronos |
| data/text/txt_item.dtx/17f611fe/1 | Le bâton d’un démon d’un / autre monde qui figea le / temps. |
| data/text/txt_item.dtx/17f611a4/0 | Pluie violette |
| data/text/txt_item.dtx/17f611a4/1 | Un sceptre fleuri poli avec la / précieuse huile d’un arbre de / foudre. |
| data/text/txt_item.dtx/17f611ae/0 | Baccara noir |
| data/text/txt_item.dtx/17f611ae/1 | Un sceptre fleuri portant une / graine d’herbe noire issue / d’une terre secrète. |
| data/text/txt_item.dtx/17f61186/0 | Bâton sacré |
| data/text/txt_item.dtx/17f61186/1 | Un sceptre fleuri créé à / partir d’un grand arbre / antique. |
| data/text/txt_item.dtx/17f61190/0 | La vie en rose |
| data/text/txt_item.dtx/17f61190/1 | Un sceptre fleuri enduit / d’extrait d’herbe / flamboyante. |
| data/text/txt_item.dtx/17f61212/0 | Exorciste |
| data/text/txt_item.dtx/17f61212/1 | Le bâton d’un démon d’un / autre monde qui plongea tout / dans le néant. |
| data/text/txt_item.dtx/17f61208/0 | Bâton de Ramuh |
| data/text/txt_item.dtx/17f61208/1 | Le bâton d’un démon d’un / autre monde qui changea le / silence en tonnerre. |
| data/text/txt_item.dtx/17f611ea/0 | Masse de Zeus |
| data/text/txt_item.dtx/17f611ea/1 | Le bâton d’un démon d’un / autre monde qui ébranla le / purgatoire. |
| data/text/txt_item.dtx/17f61122/0 | Bâton de Mahoroba |
| data/text/txt_item.dtx/17f61122/1 | Un bâton magique scellant / une gemme d’argent issue / d’une utopie légendaire. |
| data/text/txt_item.dtx/17f6112c/0 | Kagutsuchi |
| data/text/txt_item.dtx/17f6112c/1 | Un bâton magique scellant un / rubis où respire un esprit du / feu. |
| data/text/txt_item.dtx/17f61136/0 | Mizuchi |
| data/text/txt_item.dtx/17f61136/1 | Un bâton magique scellant / une gemme bleue où respire / un esprit de glace. |
| data/text/txt_item.dtx/17f61140/0 | Yakusa |
| data/text/txt_item.dtx/17f61140/1 | Un bâton magique scellant / une gemme écarlate habitée / par un esprit de foudre. |
| data/text/txt_item.dtx/17f6114a/0 | Enma |
| data/text/txt_item.dtx/17f6114a/1 | Un bâton magique scellant / une gemme noire où réside un / spectre des ténèbres. |
| data/text/txt_item.dtx/17f611b8/0 | Coussinet félin |
| data/text/txt_item.dtx/17f611b8/1 | Une baguette féline imitant / un tendre coussinet de chat. |
| data/text/txt_item.dtx/17f611c2/0 | Patte de chat |
| data/text/txt_item.dtx/17f611c2/1 | Une baguette de chat / flamboyant et furieux au poil / hérissé. |
| data/text/txt_item.dtx/17f611cc/0 | Fléau de la panthère |
| data/text/txt_item.dtx/17f611cc/1 | Une baguette de félin glacé, / sensuel et capricieux. |
| data/text/txt_item.dtx/17f611d6/0 | Gratte-dos de Fenrir |
| data/text/txt_item.dtx/17f611d6/1 | Une baguette de loup / foudroyant imitant le / coussinet de Fenrir. |
| data/text/txt_item.dtx/17f611e0/0 | Canne du chat noir |
| data/text/txt_item.dtx/17f611e0/1 | Une baguette de chat noir / dont le passage devant soi / apporterait une malédiction. |

## Vérifications

Le test check_release.py 61 compare les 1645 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `BA18147F`, SHA-256 `363f43036443b5f40109970b0a864fef5a9ada809e3ef7c275a8c7adf8e7132d`.
- Patch de 39896 octets, SHA-256 `45182d07b42d5ac349e790f12f31b756212a20098d008d380fa3292cc5d7973d`.

Manifeste translations/alpha-61.json et rapport reports/build-alpha-61.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
