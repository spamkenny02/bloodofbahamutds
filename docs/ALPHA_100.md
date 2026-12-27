# Alpha 100 · Matériaux de Belzébuth

Le manifeste ajoute 34 champs indexés et conserve sans modification les 2515 entrées précédentes. Total : 2549 entrées, soit 2434 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les nouveaux objets ; les pages du guide ajoutées précédemment conservent leur budget de six lignes. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_item.dtx/17f7c1f2/0 | Âme de Belzébuth |
| data/text/txt_item.dtx/17f7c1f2/1 | Un orbe maudit contenant la / brume toxique de Belzébuth. |
| data/text/txt_item.dtx/17f7c1fc/0 | Œil de Belzébuth |
| data/text/txt_item.dtx/17f7c1fc/1 | L’œil de Belzébuth, troublé / par une exposition constante / à la brume toxique. |
| data/text/txt_item.dtx/17f7c206/0 | Cou de Belzébuth |
| data/text/txt_item.dtx/17f7c206/1 | Un fragment de paroi / rocheuse couvert de suie, à / l’odeur nauséabonde. |
| data/text/txt_item.dtx/17f7c210/0 | Dos de Belzébuth |
| data/text/txt_item.dtx/17f7c210/1 | Un fragment de lave toxique / qui se liquéfie en libérant son / poison. |
| data/text/txt_item.dtx/17f7c21a/0 | Bras droit de Belzébuth |
| data/text/txt_item.dtx/17f7c21a/1 | Le bras droit de Belzébuth, / où une araignée géante a / tissé sa toile. |
| data/text/txt_item.dtx/17f7c224/0 | Bras gauche de Belzébuth |
| data/text/txt_item.dtx/17f7c224/1 | Le bras gauche de Belzébuth, / autour duquel s’enroule un / grand serpent. |
| data/text/txt_item.dtx/17f7c22e/0 | Nuque de Belzébuth |
| data/text/txt_item.dtx/17f7c22e/1 | Du sable toxique accumulé sur / la nuque de Belzébuth. |
| data/text/txt_item.dtx/17f7c238/0 | Genou de Belzébuth |
| data/text/txt_item.dtx/17f7c238/1 | Une poudre tendre grattée / sur le blindage qui couvre son / genou. |
| data/text/txt_item.dtx/17f7c242/0 | Ventre de Belzébuth |
| data/text/txt_item.dtx/17f7c242/1 | Un bloc de roche du ventre, / dur malgré son aspect lisse. |
| data/text/txt_item.dtx/17f7c24c/0 | Avant-bras de Belzébuth |
| data/text/txt_item.dtx/17f7c24c/1 | Un bloc de fer prélevé sur / son bras, à moitié fondu. |
| data/text/txt_item.dtx/17f7c256/0 | Corne de Belzébuth |
| data/text/txt_item.dtx/17f7c256/1 | Une corne en forme de / cheminée qui crache une / fumée toxique. |
| data/text/txt_item.dtx/17f7c260/0 | Bombe de Belzébuth |
| data/text/txt_item.dtx/17f7c260/1 | Une bombe redoutable qui / répand du poison en / explosant. |
| data/text/txt_item.dtx/17f7c26a/0 | Volcan de Belzébuth |
| data/text/txt_item.dtx/17f7c26a/1 | Un volcan producteur de / poison, dont les profondeurs / recèlent un précieux minerai. |
| data/text/txt_item.dtx/17f7c274/0 | Peau de Belzébuth |
| data/text/txt_item.dtx/17f7c274/1 | Une fine peau qui couvre les / membres et protège du / poison. |
| data/text/txt_item.dtx/17f7c27e/0 | Carapace de Belzébuth |
| data/text/txt_item.dtx/17f7c27e/1 | La carapace de Belzébuth, / élastique et résistante aux / chocs. |
| data/text/txt_item.dtx/17f7c288/0 | Armure de Belzébuth |
| data/text/txt_item.dtx/17f7c288/1 | Une armure qui couvre le / torse. Solide, mais / extrêmement lourde. |
| data/text/txt_item.dtx/17f7c292/0 | Cendres de Belzébuth |
| data/text/txt_item.dtx/17f7c292/1 | Des restes consumés et fumés / par des vapeurs toxiques. / Légèrement amers. |

## Vérifications

Le test check_release.py 100 compare les 2549 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `AE846BBF`, SHA-256 `e49f600f78002caa8ed77f830d79ea602e86dd39ceaf4798a922e6171c62a717`.
- Patch de 63140 octets, SHA-256 `fce4ce7a07c469ce8ba9ca521abee8ec8689f96978f162f0b01af78ca6fae2e1`.

Manifeste translations/alpha-100.json et rapport reports/build-alpha-100.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 100 reste une traduction partielle de 2 549 champs. Le catalogue compte 2 611 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
