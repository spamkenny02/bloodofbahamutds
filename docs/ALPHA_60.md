# Alpha 60 · Aide aux combats et suivi

Le manifeste ajoute 16 champs indexés et conserve sans modification les 1593 entrées précédentes. Total : 1609 entrées, soit 1494 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_tutorial.dtx/18ad2466/1 | Trois altérations existent : / <FF16>Lenteur<FF1F> ralentit ; <FF16>Stop<FF1F> / immobilise ; <FF16>Usure<FF1F> réduit peu / à peu les PV. |
| data/text/txt_tutorial.dtx/18ad2470/1 | La <FF16>magie<FF1F> renforce les <FF16>dégâts / spéciaux<FF1F> qui causent les / altérations. Une magie élevée / facilite leur effet. |
| data/text/txt_tutorial.dtx/18ad247a/1 | Toutes les altérations se / dissipent avec <FF16>le temps<FF1F>. |
| data/text/txt_tutorial.dtx/18ad2484/1 | Les points brillants où se / croise l’énergie du sang sont / les <FF16>cœurs<FF1F>, points faibles / souvent couverts d’armure. |
| data/text/txt_tutorial.dtx/18ad248e/1 | Les géants fournissent aussi / des ressources. Brise armures / et parties pour récolter des / <FF16>matériaux<FF1F>. |
| data/text/txt_tutorial.dtx/18ad2498/1 | Détacher un membre est une / <FF16>destruction de partie<FF1F>. Brise / les <FF16>cœurs associés<FF1F> en / respectant leurs conditions. |
| data/text/txt_tutorial.dtx/18ad24a2/1 | Certains cœurs exigent <FF16>un / coup final de près<FF1F>. Si les / coups ne font plus rien, / cherche comment t’approcher. |
| data/text/txt_tutorial.dtx/18ad24ac/1 | Quand le géant <FF16>accoste<FF1F>, / monte sur lui ! Près du cœur, / tu fais plus de dégâts et / peux détacher ses parties. |
| data/text/txt_tutorial.dtx/18ad24b6/1 | Les <FF16>infos de combat<FF1F> indiquent / les éléments et résistances du / géant. À toi de découvrir ses / altérations. |
| data/text/txt_tutorial.dtx/18ad24c0/1 | Même au corps à corps, la / portée dépasse la lame. Mais / <FF16>plus tu es près, plus tu fais / de dégâts<FF1F>. Approche ! |
| data/text/txt_tutorial.dtx/18ad24ca/1 | Frapper une partie peut / <FF16>provoquer<FF1F> un geste du géant. / Si le cœur est caché, vise / une autre partie. |
| data/text/txt_tutorial.dtx/18ad24d4/1 | Les <FF16>remèdes<FF1F> sont consommés / à chaque sortie, mais leur / bonus dépasse les accessoires. / Prépares-en et équipes-en ! |
| data/text/txt_tutorial.dtx/18ad24de/1 | Les petites bêtes laissent / parfois des soins PV/PM ou / des fragments. <FF16>Touche le / butin<FF1F> pour le prendre. |
| data/text/txt_tutorial.dtx/18ad24e3/1 | Abats un autre ennemi <FF16>assez / vite<FF1F> pour enchaîner. Une / longue chaîne augmente les / chances de butin. |
| data/text/txt_tutorial.dtx/18ad24e8/1 | Dans certaines missions, les / <FF16>portails lumineux<FF1F> mènent à / une autre zone. La position / est la clé contre les géants. |
| data/text/txt_tutorial.dtx/18ad24f2/1 | Les <FF16>portes de lumière<FF1F> sont / des barrières du géant. / <FF16>Élimine les ennemis proches<FF1F> qui / leur fournissent l’énergie. |

## Vérifications

Le test check_release.py 60 compare les 1609 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `D4F23DBB`, SHA-256 `e9defd9377fe2dc443b968adbc39d99bb645df68141d697c90f7fbcf0107bfb4`.
- Patch de 39101 octets, SHA-256 `95d2b979fdaebd6972d8136e3df3095226da4ff760bb39af7c8d64096628bb3c`.

Manifeste translations/alpha-60.json et rapport reports/build-alpha-60.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 60 reste une traduction partielle de 1 609 champs. Le catalogue compte 3 551 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
