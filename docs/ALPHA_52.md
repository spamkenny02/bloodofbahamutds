# Alpha 52 · Résumés de l’histoire II

Le manifeste ajoute 10 champs indexés et conserve sans modification les 1371 entrées précédentes. Total : 1381 entrées, soit 1266 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_quest.dtx/1815776a/1 | En suivant Aslan, <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis s’égarent dans un espace d’illusions. Les géants du passé reviennent les menacer ! |
| data/text/txt_quest.dtx/18157774/1 | Un ennemi antique bloque le / corridor. Avec la fougue du / pays des soldats, abats le / géant né de ses souvenirs ! |
| data/text/txt_quest.dtx/1815777e/1 | Les fantômes du temps / livrent des avertissements. / Quelle est la terrible nature / du géant de glace antique ? |
| data/text/txt_quest.dtx/18157788/1 | Les géants étaient humains ! / Pour percer le secret du / sang du dragon, abats le / dernier géant du corridor ! |
| data/text/txt_quest.dtx/18159e70/1 | Malgré le destin révélé, <FF53><FF30><FF30><FF30><FF30><FF30><FF30> jure de combattre Bahamut. Le dieu créateur descend dans le tonnerre ! (Pas de mission) |
| data/text/txt_quest.dtx/18159e7a/1 | Pour briser le cycle du sang / du dragon, <FF53><FF30><FF30><FF30><FF30><FF30><FF30> défie seul le dieu. Ses amis sauveront-ils <FF53><FF30><FF30><FF30><FF30><FF30><FF30> pour affronter Bahamut ensemble ? |
| data/text/txt_quest.dtx/18159e84/1 | L’héritier du sang du dragon / et son guide ont passé le / purgatoire. Le duel final / contre Bahamut commence ! |
| data/text/txt_quest.dtx/18159e8e/1 | Touché par les convictions de <FF53><FF30><FF30><FF30><FF30><FF30><FF30>, Aslan décide de briser le cycle du purgatoire. Exauce son vœu : terrasse le dieu géant Bahamut ! |
| data/text/txt_quest.dtx/18159e98/1 | Le dieu tombe, puis absorbe / la force qui le gênait. Sa / forme véritable, souveraine / du purgatoire, renaît ! |
| data/text/txt_quest.dtx/18159ea2/1 | <FF53><FF30><FF30><FF30><FF30><FF30><FF30> a choisi sa voie. Amis et anciens invocateurs portent leurs espoirs vers l’ultime duel contre Shin-Bahamut ! |

## Vérifications

Le test check_release.py 52 compare les 1381 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `BC69EA3F`, SHA-256 `d18c59eba26d1e89ee71b480dbe43a6e00a27c07f565686766d959c44e4de8e6`.
- Patch de 31490 octets, SHA-256 `9e1922c7a19b3feaac170e83198a36f5d2eae88732979f26dd8c791450a618f0`.

Manifeste translations/alpha-52.json et rapport reports/build-alpha-52.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
