# Alpha 42 · Titres de missions II

Le manifeste ajoute 55 champs indexés et conserve sans modification les 997 entrées précédentes. Total : 1052 entrées, soit 937 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_quest.dtx/18161bb6/0 | Une queue capricieuse ? |
| data/text/txt_quest.dtx/18161bc0/0 | Une cour envahissante |
| data/text/txt_quest.dtx/18161f62/0 | Ifrit, nation des soldats |
| data/text/txt_quest.dtx/18161f6c/0 | Une histoire d’invasions |
| data/text/txt_quest.dtx/18161f76/0 | Tactique : matériaux rares |
| data/text/txt_quest.dtx/18161f80/0 | Bataille ardente : Fûrin / Kazan |
| data/text/txt_quest.dtx/18161f8a/0 | Ferroll-Ifrit |
| data/text/txt_quest.dtx/18161f94/0 | L’âme des flammes |
| data/text/txt_quest.dtx/18161f9e/0 | Mythes des géants : le Livre / des Rois |
| data/text/txt_quest.dtx/18161fa8/0 | Un toast à la victoire ? |
| data/text/txt_quest.dtx/18161fb2/0 | Voyage au purgatoire : le / terminus |
| data/text/txt_quest.dtx/18161fbc/0 | Le rempart géant qui / embrasse le ciel |
| data/text/txt_quest.dtx/1816234a/0 | D’infinies possibilités |
| data/text/txt_quest.dtx/18162354/0 | Rumeurs sur Gilgamesh |
| data/text/txt_quest.dtx/1816235e/0 | Bloquez le lieu d’exécution ! |
| data/text/txt_quest.dtx/18162368/0 | Un géant à deux têtes ? |
| data/text/txt_quest.dtx/18162372/0 | La voie du héros |
| data/text/txt_quest.dtx/1816237c/0 | Le voyageur en quête de / l’épée légendaire |
| data/text/txt_quest.dtx/18162386/0 | Le gardien du purgatoire |
| data/text/txt_quest.dtx/18162390/0 | Les lames de Gilgamesh |
| data/text/txt_quest.dtx/18162732/0 | Variantes : leur raison d’être |
| data/text/txt_quest.dtx/1816273c/0 | Un pas vers la vérité / d’Altair |
| data/text/txt_quest.dtx/18162746/0 | Les géants, péché offert par / les dieux |
| data/text/txt_quest.dtx/18162750/0 | Briser les cornes |
| data/text/txt_quest.dtx/1816275a/0 | L’invasion d’un autre monde |
| data/text/txt_quest.dtx/18162764/0 | Voyage au purgatoire : / patrie détruite |
| data/text/txt_quest.dtx/1816276e/0 | Le déferlement des terres |
| data/text/txt_quest.dtx/18162778/0 | Le poing géant à double / tranchant |
| data/text/txt_quest.dtx/18162782/0 | À table, les géants ! |
| data/text/txt_quest.dtx/1816278c/0 | Mythes des géants : la / balance divine |
| data/text/txt_quest.dtx/18162b1a/0 | Le destin des prêtresses |
| data/text/txt_quest.dtx/18162b24/0 | Le mystère scellé |
| data/text/txt_quest.dtx/18162b2e/0 | Libérez la zone interdite ! |
| data/text/txt_quest.dtx/18162b38/0 | Le chant de Shiva |
| data/text/txt_quest.dtx/18162b42/0 | Le secret du tremblement ? |
| data/text/txt_quest.dtx/18162b4c/0 | Les pierres flottantes de la / déesse |
| data/text/txt_quest.dtx/18162b56/0 | Une peine cachée |
| data/text/txt_quest.dtx/18162b60/0 | Les montagnes de la déesse |
| data/text/txt_quest.dtx/18162b6a/0 | Le prix de l’innocence |
| data/text/txt_quest.dtx/18162f02/0 | Apprends-lui à s’asseoir ! |
| data/text/txt_quest.dtx/18162f0c/0 | Vanargand, chasseur des / nuages |
| data/text/txt_quest.dtx/18162f16/0 | Le regard du loup obscur |
| data/text/txt_quest.dtx/18162f20/0 | Apprends-lui à se coucher ! |
| data/text/txt_quest.dtx/18162f2a/0 | Le hurlement de la lune rouge |
| data/text/txt_quest.dtx/18162f34/0 | Mythes des géants : les deux / loups |
| data/text/txt_quest.dtx/18162f3e/0 | Une queue bien léchée ? |
| data/text/txt_quest.dtx/18162f48/0 | Les vestiges du loup solitaire |
| data/text/txt_quest.dtx/181632ea/0 | Maîtriser la bête déchaînée |
| data/text/txt_quest.dtx/181632f4/0 | Le colosse qui s’effondre |
| data/text/txt_quest.dtx/181632fe/0 | Visez l’angle mort ! |
| data/text/txt_quest.dtx/18163308/0 | Le trésor du volcan toxique |
| data/text/txt_quest.dtx/18163312/0 | Le repos désiré du géant |
| data/text/txt_quest.dtx/1816331c/0 | Une générosité admirable |
| data/text/txt_quest.dtx/18163326/0 | La terreur aux deux cornes |
| data/text/txt_quest.dtx/18163330/0 | Ce qu’apportent les variantes |

## Vérifications

Le test check_release.py 42 compare les 1052 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `0914D6FB`, SHA-256 `88d07ea045398b77858f9d45c82a82ae3ad434a3a8e32dd3819474f10617dc76`.
- Patch de 21053 octets, SHA-256 `ee4363891b84e6550c7d1322fb7724cd20b3719e1967c5ca7039efc0f651413c`.

Manifeste translations/alpha-42.json et rapport reports/build-alpha-42.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.
