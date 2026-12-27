# Alpha 47 · Titres honorifiques II

Le manifeste ajoute 34 champs indexés et conserve sans modification les 1242 entrées précédentes. Total : 1276 entrées, soit 1161 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_honor.dtx/18427ae4/0 | Guerrier farouche |
| data/text/txt_honor.dtx/18427ae4/1 | Combattant aguerri / par de nombreuses batailles / contre Gigant, au point / d’être nommé expert. |
| data/text/txt_honor.dtx/18427aee/0 | Patriote sincère |
| data/text/txt_honor.dtx/18427aee/1 | Surnom donné par Gigant / à qui a combattu le géant / sans relâche, avec la force / d’un dieu guerrier. |
| data/text/txt_honor.dtx/18427b3e/0 | Chasseur de loups |
| data/text/txt_honor.dtx/18427b3e/1 | Titre offert par la lune / au-dessus des nuages / à un chasseur débutant / qui vise Fenrir. |
| data/text/txt_honor.dtx/18427b48/0 | Chasseur au clair de lune |
| data/text/txt_honor.dtx/18427b48/1 | Titre offert par la lune / qui veille sur le chasseur / consacrant ses nuits / à la chasse aux géants. |
| data/text/txt_honor.dtx/18427b52/0 | Chasseur de la nuit |
| data/text/txt_honor.dtx/18427b52/1 | Qui a tout chassé connaît / le vide d’une vie sans cible. / Titre offert par la lune / au chasseur solitaire. |
| data/text/txt_honor.dtx/18427ba2/0 | Vermine |
| data/text/txt_honor.dtx/18427ba2/1 | Vous, les recrues, / n’êtes que de la vermine ! / Continuez les exercices ! / (Sergent instructeur) |
| data/text/txt_honor.dtx/18427bac/0 | Vermine entraînée |
| data/text/txt_honor.dtx/18427bac/1 | Vous n’êtes que / de la vermine entraînée ! / Achevez la sélection ! / (Sergent instructeur) |
| data/text/txt_honor.dtx/18427bb6/0 | Vingtième unité de feu |
| data/text/txt_honor.dtx/18427bb6/1 | Sélection au combat réussie ! / Vous rejoignez l’unité / spéciale contre les géants. / (Sergent instructeur) |
| data/text/txt_honor.dtx/18427c06/0 | Épéiste au poireau |
| data/text/txt_honor.dtx/18427c06/1 | Titre d’épéiste inventé / par Gilgamesh pour / endormir la méfiance ennemie. / Son effet reste inconnu. |
| data/text/txt_honor.dtx/18427c10/0 | Repas d’Enkidu |
| data/text/txt_honor.dtx/18427c10/1 | Titre d’épéiste inventé / par Gilgamesh pour / endormir la méfiance ennemie. / Son effet reste inconnu. |
| data/text/txt_honor.dtx/18427c1a/0 | Chevalier de Gilgamesh |
| data/text/txt_honor.dtx/18427c1a/1 | Titre d’épéiste inventé / par Gilgamesh pour / endormir la méfiance ennemie. / Son effet reste inconnu. |
| data/text/txt_honor.dtx/18427c6a/0 | Prix de l’effort |
| data/text/txt_honor.dtx/18427c6a/1 | Honneur martial de Gladion / accordé à un combattant / jugé inférieur qui a vaincu / un ennemi puissant. |
| data/text/txt_honor.dtx/18427c74/0 | Prix d’excellence |
| data/text/txt_honor.dtx/18427c74/1 | Honneur martial de Gladion / offert à un jeune guerrier / dont les résultats dépassent / toutes les attentes. |
| data/text/txt_honor.dtx/18427c7e/0 | Victoire extraordinaire ! |
| data/text/txt_honor.dtx/18427c7e/1 | Honneur martial de Gladion / accordé à un combattant / qui a brillamment gagné / malgré son rang inférieur. |
| data/text/txt_honor.dtx/18427cce/0 | Coureur de cuisses |
| data/text/txt_honor.dtx/18427cce/1 | Preuve du brave qui a / affronté Shiva, la reine / réputée imprenable, / pour approcher son cœur. |
| data/text/txt_honor.dtx/18427cd8/0 | Séducteur |
| data/text/txt_honor.dtx/18427cd8/1 | Preuve d’un héros captivé / par le charme trouble / de Shiva, brûlant de désir / dans son corps et son âme. |
| data/text/txt_honor.dtx/18427ce2/0 | Maître de la zone interdite |
| data/text/txt_honor.dtx/18427ce2/1 | Preuve d’un héros décadent / qui a défié sans relâche / la reine Shiva jusqu’à / la faire céder entièrement. |

## Vérifications

Le test check_release.py 47 compare les 1276 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `4AAE6F32`, SHA-256 `d3542162c3d99291d4af923f43154672bf52a17d0f56f341cdebe83360fdc5e1`.
- Patch de 27247 octets, SHA-256 `758918deae92010063288b0739e8db80fd136e72d77dbaaab15be6fc3d4a1630`.

Manifeste translations/alpha-47.json et rapport reports/build-alpha-47.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
