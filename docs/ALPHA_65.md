# Alpha 65 · Bestiaire et suivi du corpus

Le manifeste ajoute 10 champs indexés et conserve sans modification les 1701 entrées précédentes. Total : 1711 entrées, soit 1596 champs DTX, 39 champs événementiels et 76 champs de crédits.

Les sources sont vérifiées et les contrôles conservés. Les lignes calculables ont un plafond prudent de 195 pixels et quatre lignes maximum pour les objets, six pour les nouvelles pages du guide, conformément au budget de lignes observé dans les sources de ces pages. Les champs avec expansions de contrôles inconnues n’ont pas de limite de largeur appliquée ; leur mesure est explicitement inconnue. Le japonais reste la source prioritaire et l’anglais une référence secondaire. Les contrôles hors saut de ligne sont conservés. Les seuils ne mesurent pas les dimensions réelles des fenêtres.

## Textes ajoutés

| Identifiant de menu | Français |
| --- | --- |
| data/text/txt_tutorial.dtx/18ad2592/1 | <FF16>Chien-canon<FF1F> : né pour tirer / des projectiles par la bouche. / Son plus grand souci ? Sa / nourriture finit toujours en / miettes. |
| data/text/txt_tutorial.dtx/18ad259c/1 | <FF16>Voluga<FF1F> : il encaisse tout. / Même blessé ou frappé, il ne / cède jamais : un grand frère / fiable parmi les petites bêtes. |
| data/text/txt_tutorial.dtx/18ad25a6/1 | <FF16>Gelbitz<FF1F> : résiste aux coups / ordinaires mais craint un / élément précis. Un drôle de / caractère, sensible aussi à la / gentillesse. |
| data/text/txt_tutorial.dtx/18ad25b0/1 | <FF16>Kilptera<FF1F> : fond du ciel et / taille sans discuter. La taille, / la forme et le tranchant de / sa lame distinguent les mâles / forts. |
| data/text/txt_tutorial.dtx/18ad25ba/1 | <FF16>Jabira<FF1F> : trois frères des / altérations. L’aîné vert use / les PV, le cadet bleu / ralentit, le benjamin jaune / immobilise. |
| data/text/txt_tutorial.dtx/18ad25c4/1 | <FF16>Elemens<FF1F> : feu, glace, foudre / et ténèbres, le quatuor / dansant ! Des idoles trop / occupées pour se réunir / toutes à la fois. |
| data/text/txt_tutorial.dtx/18ad25ce/1 | <FF16>Potbone<FF1F> : grand fumeur des / petites bêtes. Ne le secoue / pas trop : une fois excité, / plus personne ne peut / l’arrêter ! |
| data/text/txt_tutorial.dtx/18ad25d8/1 | <FF16>Hirarabel<FF1F> : sa danse / flottante apaise le cœur. / Mais ses soins vont au / géant. Il faut savoir rester / ferme. |
| data/text/txt_tutorial.dtx/18ad25e2/1 | <FF16>Vautour-mage<FF1F> : un des deux / chefs des petites bêtes. Sa / puissante magie et sa force / supérieure lui valent la / confiance du géant. |
| data/text/txt_tutorial.dtx/18ad25ec/1 | <FF16>Chevalier claymore<FF1F> : un des / deux chefs. Ses gestes lents / cachent des coups terribles. / Taciturne, parfois satisfait. |

## Vérifications

Le test check_release.py 65 compare les 1711 textes encodés attendus et chaque champ non modifié, vérifie la conservation exacte du manifeste précédent, les sections exécutables et la FNT, les 1 245 références de script, les limites et la reconstruction déterministe. Les textes trop hauts et les limites invalides sont refusés. Le patch décodé est identique au build.

- Base JP CRC32 `1306A2ED`.
- ROM CRC32 `B1539749`, SHA-256 `56314e94ae6da5a17adfde02b336e9dbfbad14bf3c30a5c38ef30364a8b901d6`.
- Patch de 43643 octets, SHA-256 `f465c7292e94c9f6846dbde033467946e276868c6ddde16a1de419c8547feac7`.

Manifeste translations/alpha-65.json et rapport reports/build-alpha-65.json.

Aucun test en émulateur effectué, conformément à la demande du mainteneur. Les nouveaux champs restent à valider visuellement. Les observations antérieures Alpha 05 ne valident pas ce build.

Alpha 65 reste une traduction partielle de 1 711 champs. Le catalogue compte 3 449 textes encore à traduire, 835 champs vides ou espaces, 725 contrôles seuls, 730 cellules du clavier japonais conservées et 192 champs de crédits encore à revoir. Les 6 458 entrées initiales ne sont pas toutes traduites. Voir TRADUCTION_EN_LOT.md pour les commandes et les limites de couverture. La jouabilité de bout en bout n’est pas validée. Les textes narratifs au-delà du premier bloc, les images, les crédits et les ressources non indexées restent à traiter.
