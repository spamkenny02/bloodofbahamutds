# Alpha 50 · Résumés de missions II et suivi

Le manifeste ajoute 10 champs indexés et conserve sans modification les 1350 entrées précédentes. Total : 1360 entrées, soit 1245 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_quest.dtx/1815023a/1 | Face au géant, <FF56><FF30><FF30><FF30><FF30><FF30><FF30> se rappelle / les braves de sa patrie / qui affrontèrent Ifrit. / Le groupe rejoint la bataille. |
| data/text/txt_quest.dtx/18150244/1 | Les soldats d’Ifrit sont morts / face au géant. Un seul / aurait survécu. La bête / de feu passe à l’assaut ! |
| data/text/txt_quest.dtx/1815024e/1 | Ifrit attaque sans relâche. / Comment lui résister ? / <FF56><FF30><FF30><FF30><FF30><FF30><FF30> mène l’avant-garde / et semble détenir un secret… |
| data/text/txt_quest.dtx/18150258/1 | <FF56><FF30><FF30><FF30><FF30><FF30><FF30> cherche un lieu où mourir. / Est-il le survivant d’Ifrit ? / Sa façon de combattre cache / la clé pour vaincre Ifrit ! |
| data/text/txt_quest.dtx/18150262/1 | Le général <FF56><FF30><FF30><FF30><FF30><FF30><FF30> jure de vaincre / pour ses soldats défunts. / <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis le rejoignent. / L’ultime combat commence ! |
| data/text/txt_quest.dtx/1815294a/1 | Gilgamesh attaque avec / ses six bras armés d’épées / le groupe de <FF53><FF30><FF30><FF30><FF30><FF30><FF30>. Sur son dos, / une présence inattendue… ! |
| data/text/txt_quest.dtx/18152954/1 | Le géant ignore les coups / sur son cœur. <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et les siens / ont-ils libéré sa puissance ? / Résiste pour sauver Aslan ! |
| data/text/txt_quest.dtx/1815295e/1 | Pour sauver Aslan captif, / <FF54><FF30><FF30><FF30><FF30><FF30><FF30> a conçu un plan secret. / <FF53><FF30><FF30><FF30><FF30><FF30><FF30> et ses amis parviendront-ils / à le délivrer de Gilgamesh ? |
| data/text/txt_quest.dtx/18152968/1 | Gilgamesh est déchaîné. / Que veut vraiment Aslan / en vous barrant la route ? / Brise le cœur du géant ! |
| data/text/txt_quest.dtx/18152972/1 | Aslan peut se changer / en dragon, comme <FF53><FF30><FF30><FF30><FF30><FF30><FF30>, / grâce à l’invocation. / Vaincs Gilgamesh et enquête. |

## Vérifications

Le test check_release.py 50 compare les 1360 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `BD59287D`, SHA-256 `ba4876c179dbe28dc78e4b47ae5de6a2955a8843c5c97343dbed9ccb7e00da97`.
- Patch de 29939 octets, SHA-256 `3b210d1b6b8600607f46dad0ddd68bc61d7de66b31eb278f7fbf731f7d760737`.

Manifeste translations/alpha-50.json et rapport reports/build-alpha-50.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 50 reste une traduction partielle de 1 360 champs. Le catalogue compte 3 800 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
